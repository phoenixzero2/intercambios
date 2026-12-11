'''
Created on Nov 24, 2026

@author: lmo
'''
import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Any

from .interfaces import IConfiguration

BASE_DIR_EXTERNO = Path.cwd() / "src"
BASE_DIR_INTERNO = Path(__file__).resolve().parent.parent
BASE_DIR = BASE_DIR_EXTERNO if BASE_DIR_EXTERNO.exists() else BASE_DIR_INTERNO
APPSETTINGS_PATH = BASE_DIR / "appsettings.json"


class DynamicConfiguration:
    """Envoltorio dinámico recursivo estilo IConfiguration de .NET."""

    def __init__(self, data: dict[str, Any]):
        # Guardamos el diccionario crudo evitando recursión en __setattr__
        object.__setattr__(self, "_data", {})
        for key, value in data.items():
            self._data[key] = self._wrap(value)

    @classmethod
    def _wrap(cls, value: Any) -> Any:
        if isinstance(value, dict):
            return cls(value)
        if isinstance(value, list):
            return [cls._wrap(item) for item in value]
        return value

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"La clave de configuración '{name}' no existe en appsettings.json")

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def get(self, key: str, default: Any = None) -> Any:
        """Permite rutas con puntos, ej: config.get('database.url', 'sqlite://')"""
        keys = key.split(".")
        current: Any = self._data
        for k in keys:
            if isinstance(current, DynamicConfiguration):
                current = current._data.get(k)
            elif isinstance(current, dict):
                current = current.get(k)
            else:
                return default
            if current is None:
                return default
        return current

    def to_dict(self) -> dict[str, Any]:
        result = {}
        for k, v in self._data.items():
            if isinstance(v, DynamicConfiguration):
                result[k] = v.to_dict()
            elif isinstance(v, list):
                result[k] = [i.to_dict() if isinstance(i, DynamicConfiguration) else i for i in v]
            else:
                result[k] = v
        return result


def _apply_env_overrides(data: dict[str, Any]) -> dict[str, Any]:
    """Sobrescribe dinámicamente valores del JSON si existen variables de entorno (ej. DATABASE__URL)."""
    for env_key, env_val in os.environ.items():
        if "__" in env_key:
            parts = [p.lower() for p in env_key.split("__")]
            current = data
            for part in parts[:-1]:
                if part not in current or not isinstance(current[part], dict):
                    current[part] = {}
                current = current[part]
            # Casteo básico de tipos comunes desde string
            current[parts[-1]] = _parse_env_value(env_val)
    return data


def _parse_env_value(val: str) -> Any:
    if val.lower() == "true":
        return True
    if val.lower() == "false":
        return False
    if val.isdigit():
        return int(val)
    try:
        return float(val)
    except ValueError:
        return val


@lru_cache
def get_configuration() -> IConfiguration:
    """Singleton que carga el JSON una sola vez y devuelve la interfaz genérica."""
    raw_data: dict[str, Any] = {}
    if APPSETTINGS_PATH.exists():
        with open(APPSETTINGS_PATH, "r", encoding="utf-8") as f:
            raw_data = json.load(f)

    merged_data = _apply_env_overrides(raw_data)
    return DynamicConfiguration(merged_data)

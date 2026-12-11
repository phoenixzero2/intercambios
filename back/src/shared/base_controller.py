'''
Created on Nov 24, 2026

@author: lmo
'''
import inspect
from enum import Enum
from typing import Any, Callable
from fastapi import APIRouter
from functools import wraps


class HttpMethod(str, Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"

#Decorador principal que asigna el valor a self.router
def endpoint(path: str, method: HttpMethod, **kwargs: Any) -> Callable:
    """Marca un método de la subclase con una única ruta y un verbo HttpMethod."""
    def decorator(func: Callable) -> Callable:
        func._endpoint_config = {"path": path, "method": method.value, "kwargs": kwargs}
        return func
    return decorator


class BaseController:
    def __init__(self, prefix: str = "", tags: list[str] | None = None):
        self.router = APIRouter(prefix=prefix, tags=tags or [])
        self._register_routes()

    def _register_routes(self) -> None:
        for attr_name in dir(self):
            if attr_name.startswith("__") or attr_name == "router":
                continue

            attr = getattr(self, attr_name)
            if callable(attr) and hasattr(attr, "_endpoint_config"):
                config = attr._endpoint_config
                wrapped_endpoint = self._bind_endpoint(attr)
                
                self.router.add_api_route(
                    path=config["path"],
                    endpoint=wrapped_endpoint,
                    methods=[config["method"]],
                    **config["kwargs"],
                )
    
    @staticmethod
    def _bind_endpoint(bound_method: Callable) -> Callable:
        """Crea un wrapper limpio sin 'self' en su firma para que FastAPI inyecte el Body y Depends."""
        sig = inspect.signature(bound_method)

        @wraps(bound_method)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return bound_method(*args, **kwargs)

        wrapper.__signature__ = sig
        return wrapper

'''
Created on Nov 24, 2026

@author: lmo
'''
from typing import Any
from typing import Protocol


class IConfiguration(Protocol):
    def __getattr__(self, name: str) -> Any: ...
    def __getitem__(self, key: str) -> Any: ...
    def get(self, key: str, default: Any = None) -> Any: ...
    def to_dict(self) -> dict[str, Any]: ...

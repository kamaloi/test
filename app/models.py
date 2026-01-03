from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict
import uuid


@dataclass
class Company:
    id: str
    name: str
    phone: str
    address: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self) -> Dict[str, str]:
        return self.__dict__.copy()


@dataclass
class Customer:
    id: str
    company_id: str
    name: str
    phone: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def to_dict(self) -> Dict[str, str]:
        return self.__dict__.copy()


@dataclass
class Premium:
    id: str
    company_id: str
    amount: float
    note: str
    date: str

    def to_dict(self) -> Dict[str, str]:
        return self.__dict__.copy()


@dataclass
class Transfer:
    id: str
    source_company_id: str
    target_company_id: str
    amount: float
    note: str
    date: str

    def to_dict(self) -> Dict[str, str]:
        return self.__dict__.copy()


def new_id() -> str:
    return uuid.uuid4().hex

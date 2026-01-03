from __future__ import annotations

from datetime import date
from typing import Dict, List, Tuple

from . import storage
from .models import Company, Customer, Premium, Transfer, new_id


def _find_company(data: Dict, company_id: str) -> Dict | None:
    return next((c for c in data.get("companies", []) if c["id"] == company_id), None)


def list_companies() -> List[Dict]:
    data = storage.load_data()
    return data.get("companies", [])


def add_company(name: str, phone: str, address: str) -> Company:
    data = storage.load_data()
    company = Company(id=new_id(), name=name, phone=phone, address=address)
    data.setdefault("companies", []).append(company.to_dict())
    storage.save_data(data)
    return company


def add_customer(company_id: str, name: str, phone: str) -> Customer:
    data = storage.load_data()
    company = _find_company(data, company_id)
    if not company:
        raise ValueError("معرّف الشركة غير موجود")
    customer = Customer(id=new_id(), company_id=company_id, name=name, phone=phone)
    data.setdefault("customers", []).append(customer.to_dict())
    storage.save_data(data)
    return customer


def list_customers(company_id: str) -> List[Dict]:
    data = storage.load_data()
    return [c for c in data.get("customers", []) if c["company_id"] == company_id]


def record_premium(company_id: str, amount: float, note: str, dt: str | None = None) -> Premium:
    data = storage.load_data()
    if not _find_company(data, company_id):
        raise ValueError("معرّف الشركة غير موجود")
    dt = dt or date.today().isoformat()
    premium = Premium(id=new_id(), company_id=company_id, amount=float(amount), note=note, date=dt)
    data.setdefault("premiums", []).append(premium.to_dict())
    storage.save_data(data)
    return premium


def record_transfer(source_company_id: str, target_company_id: str, amount: float, note: str, dt: str | None = None) -> Transfer:
    data = storage.load_data()
    if not _find_company(data, source_company_id):
        raise ValueError("معرّف شركة المصدر غير موجود")
    if not _find_company(data, target_company_id):
        raise ValueError("معرّف شركة الوجهة غير موجود")
    dt = dt or date.today().isoformat()
    transfer = Transfer(
        id=new_id(),
        source_company_id=source_company_id,
        target_company_id=target_company_id,
        amount=float(amount),
        note=note,
        date=dt,
    )
    data.setdefault("transfers", []).append(transfer.to_dict())
    storage.save_data(data)
    return transfer


def company_report(company_id: str) -> Dict[str, float | List[Dict]]:
    data = storage.load_data()
    company = _find_company(data, company_id)
    if not company:
        raise ValueError("معرّف الشركة غير موجود")

    premiums = [p for p in data.get("premiums", []) if p["company_id"] == company_id]
    sent = [t for t in data.get("transfers", []) if t["source_company_id"] == company_id]
    received = [t for t in data.get("transfers", []) if t["target_company_id"] == company_id]

    total_premiums = sum(p["amount"] for p in premiums)
    total_sent = sum(t["amount"] for t in sent)
    total_received = sum(t["amount"] for t in received)
    balance = total_premiums + total_received - total_sent

    return {
        "company": company,
        "total_premiums": total_premiums,
        "total_sent": total_sent,
        "total_received": total_received,
        "balance": balance,
        "premiums": premiums,
        "transfers_sent": sent,
        "transfers_received": received,
    }

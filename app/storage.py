from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

# مسار ملف البيانات الافتراضي
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "data.json"


def ensure_data_file(path: Path = DATA_PATH) -> None:
    """إنشاء ملف البيانات إذا لم يكن موجوداً."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        payload: Dict[str, Any] = {
            "companies": [],
            "customers": [],
            "premiums": [],
            "transfers": [],
        }
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def load_data(path: Path = DATA_PATH) -> Dict[str, Any]:
    ensure_data_file(path)
    return json.loads(path.read_text(encoding="utf-8"))


def save_data(payload: Dict[str, Any], path: Path = DATA_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

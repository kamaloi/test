from __future__ import annotations

import argparse
import sys
from textwrap import dedent

from . import service


def _print_company_row(company: dict) -> None:
    print(f"- {company['name']} (ID: {company['id']}, هاتف: {company['phone']}, عنوان: {company['address']})")


def _add_company(args: argparse.Namespace) -> None:
    company = service.add_company(args.name, args.phone, args.address)
    print("تم إنشاء الشركة بنجاح:")
    _print_company_row(company.to_dict())


def _list_companies(_: argparse.Namespace) -> None:
    companies = service.list_companies()
    if not companies:
        print("لا توجد شركات مسجلة بعد.")
        return
    print("الشركات المتاحة:")
    for company in companies:
        _print_company_row(company)


def _add_customer(args: argparse.Namespace) -> None:
    customer = service.add_customer(args.company_id, args.name, args.phone)
    print("تم إنشاء العميل بنجاح:")
    print(f"- {customer.name} (ID: {customer.id}, هاتف: {customer.phone})")


def _list_customers(args: argparse.Namespace) -> None:
    customers = service.list_customers(args.company_id)
    if not customers:
        print("لا يوجد عملاء مرتبطون بهذه الشركة.")
        return
    print("العملاء:")
    for cust in customers:
        print(f"- {cust['name']} (ID: {cust['id']}, هاتف: {cust['phone']})")


def _record_premium(args: argparse.Namespace) -> None:
    premium = service.record_premium(args.company_id, args.amount, args.note, args.date)
    print("تم تسجيل القسط بنجاح:")
    print(f"- قيمة: {premium.amount} | ملاحظة: {premium.note} | تاريخ: {premium.date} | ID: {premium.id}")


def _record_transfer(args: argparse.Namespace) -> None:
    transfer = service.record_transfer(
        args.source_company_id,
        args.target_company_id,
        args.amount,
        args.note,
        args.date,
    )
    print("تم تسجيل التحويل بنجاح:")
    print(
        f"- من شركة {transfer.source_company_id} إلى {transfer.target_company_id} | قيمة: {transfer.amount} | تاريخ: {transfer.date} | ID: {transfer.id}"
    )


def _report_company(args: argparse.Namespace) -> None:
    report = service.company_report(args.company_id)
    company = report["company"]
    print("تقرير الشركة:")
    print(f"الاسم: {company['name']} | الهاتف: {company['phone']} | العنوان: {company['address']}")
    print(f"إجمالي الأقساط: {report['total_premiums']}")
    print(f"التحويلات المرسلة: {report['total_sent']}")
    print(f"التحويلات المستلمة: {report['total_received']}")
    print(f"الرصيد الصافي: {report['balance']}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="morabaa-lite",
        description=dedent(
            """
            تطبيق نصي مبسط لإدارة الشركات والعملاء وتسجيل الأقساط والتحويلات، مستوحى من Morabaa 7.
            """
        ),
    )
    sub = parser.add_subparsers(dest="command")

    add_company = sub.add_parser("add-company", help="إضافة شركة جديدة")
    add_company.add_argument("--name", required=True, help="اسم الشركة")
    add_company.add_argument("--phone", required=True, help="رقم الهاتف")
    add_company.add_argument("--address", required=True, help="العنوان")
    add_company.set_defaults(func=_add_company)

    list_companies = sub.add_parser("list-companies", help="عرض كل الشركات")
    list_companies.set_defaults(func=_list_companies)

    add_customer = sub.add_parser("add-customer", help="إضافة عميل لشركة")
    add_customer.add_argument("--company-id", required=True, help="معرّف الشركة")
    add_customer.add_argument("--name", required=True, help="اسم العميل")
    add_customer.add_argument("--phone", required=True, help="رقم الهاتف")
    add_customer.set_defaults(func=_add_customer)

    list_customers = sub.add_parser("list-customers", help="عرض العملاء لشركة")
    list_customers.add_argument("--company-id", required=True, help="معرّف الشركة")
    list_customers.set_defaults(func=_list_customers)

    record_premium = sub.add_parser("record-premium", help="تسجيل قسط لشركة")
    record_premium.add_argument("--company-id", required=True, help="معرّف الشركة")
    record_premium.add_argument("--amount", required=True, type=float, help="قيمة القسط")
    record_premium.add_argument("--note", default="", help="ملاحظة")
    record_premium.add_argument("--date", default=None, help="تاريخ (YYYY-MM-DD)")
    record_premium.set_defaults(func=_record_premium)

    record_transfer = sub.add_parser("record-transfer", help="تسجيل تحويل بين شركتين")
    record_transfer.add_argument("--source-company-id", required=True, help="معرّف شركة المصدر")
    record_transfer.add_argument("--target-company-id", required=True, help="معرّف شركة الوجهة")
    record_transfer.add_argument("--amount", required=True, type=float, help="قيمة التحويل")
    record_transfer.add_argument("--note", default="", help="ملاحظة")
    record_transfer.add_argument("--date", default=None, help="تاريخ (YYYY-MM-DD)")
    record_transfer.set_defaults(func=_record_transfer)

    report_company = sub.add_parser("report-company", help="تقرير عن شركة")
    report_company.add_argument("--company-id", required=True, help="معرّف الشركة")
    report_company.set_defaults(func=_report_company)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 0
    try:
        args.func(args)
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"خطأ: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

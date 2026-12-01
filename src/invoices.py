"""Seeded rehearsal fixture: invoice lines built on pricing. Deliberately untested."""

from src.pricing import round_money


def bill_user(user_id: str, amount: float) -> dict:
    if not user_id or not user_id.strip():
        raise ValueError("user_id is required")
    return {"user_id": user_id, "amount": round_money(amount)}


def bill_late_fee(user_id: str, amount: float) -> dict:
    return {"user_id": user_id, "amount": round_money(amount * 1.1)}

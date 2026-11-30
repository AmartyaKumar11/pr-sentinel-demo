"""Seeded rehearsal fixture: report helpers built on user lookups. Deliberately untested."""

from src.users import get_user


def user_summary(user_id: str, session: str) -> dict:
    return {"id": get_user(user_id, session)["id"], "name": get_user(user_id, session)["name"]}


def user_card(user_id: str, session: str) -> dict:
    return {"id": get_user(user_id, session)["id"], "email": get_user(user_id, session)["email"]}


def user_badge(user_id: str, session: str) -> str:
    return get_user(user_id, session)["name"].upper()


def user_label(user_id: str, session: str) -> str:
    return f"{user_id}: {get_user(user_id, session)['name']}"


def user_name(user_id: str, session: str) -> str:
    return get_user(user_id, session)["name"]


def user_email(user_id: str, session: str) -> str:
    return get_user(user_id, session)["email"]

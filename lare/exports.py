"""Lare skill exports."""
from __future__ import annotations

import importlib.util
import os
import sys
from datetime import date
from typing import Any

__all__ = [
    "lare_sessions",
    "lare_session_detail",
    "lare_find_members",
    "lare_member_detail",
    "lare_member_bookings",
    "lare_member_credits",
    "lare_extend_credits",
    "lare_member_export",
    "lare_book",
    "lare_waitlist",
    "lare_cancel_booking",
    "lare_check_in",
    "lare_no_show",
    "lare_change_spot",
    "lare_products",
    "lare_orders",
    "lare_create_payment_link",
    "lare_subscriptions",
    "lare_subscription_pause",
    "lare_subscription_resume",
    "lare_subscription_cancel",
    "lare_subscription_plan_change_options",
    "lare_subscription_plan_change_preview",
    "lare_subscription_plan_change",
    "lare_templates",
    "lare_create_template",
    "lare_generate_template",
    "lare_cms_pages",
    "lare_cms_create_page",
    "lare_cms_update_page",
    "lare_cms_publish_page",
    "lare_cms_set_theme",
    "lare_public_studio",
    "lare_public_website",
    "lare_reports_sales",
]

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("_lare_client", os.path.join(_here, "client.py"))
_client = importlib.util.module_from_spec(_spec)
sys.modules["_lare_client"] = _client
_spec.loader.exec_module(_client)
call = _client.call


# ── Schedule & Bookings ──────────────────────────────────────────────────────

def lare_sessions(date_value: str | None = None, *, date_from: str | None = None, date_to: str | None = None):
    if date_from or date_to:
        query = {"date_from": date_from, "date_to": date_to}
    else:
        query = {"date": date_value or date.today().isoformat()}
    return call("GET", "/api/v1/sessions", query=query)


def lare_session_detail(session_token: str):
    return call("GET", f"/api/v1/sessions/{session_token}")


def lare_book(session_token: str, user_id: int, spot: str | None = None, guest_name: str | None = None):
    body: dict[str, Any] = {"member_id": int(user_id)}
    if spot:
        body["spot"] = spot
    if guest_name and str(guest_name).strip():
        body["guest_name"] = str(guest_name).strip()
    return call("POST", f"/api/v1/sessions/{session_token}/bookings", body=body)


def lare_waitlist(session_token: str, user_id: int):
    return call("POST", f"/api/v1/sessions/{session_token}/waitlist", body={"member_id": int(user_id)})


def lare_cancel_booking(booking_token: str):
    return call("POST", f"/api/v1/bookings/{booking_token}/cancel", body={})


def lare_check_in(booking_token: str):
    return call("POST", f"/api/v1/bookings/{booking_token}/check-in", body={})


def lare_no_show(booking_token: str):
    return call("POST", f"/api/v1/bookings/{booking_token}/no-show", body={})


def lare_change_spot(booking_token: str, spot: str):
    return call("POST", f"/api/v1/bookings/{booking_token}/spot", body={"spot": str(spot)})


# ── Members & Credits ────────────────────────────────────────────────────────

def lare_find_members(search: str = "", page: int = 1):
    return call("GET", "/api/v1/members", query={"search": search, "page": page, "is_staff": "false"})


def lare_member_detail(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}")


def lare_member_bookings(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/bookings")


def lare_member_credits(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/credits")


def lare_extend_credits(
    member_id: int,
    *,
    days: int | None = None,
    expires_at: str | None = None,
    grant_id: int | None = None,
    note: str = "",
):
    body: dict[str, Any] = {}
    if days is not None:
        body["days"] = int(days)
    if expires_at:
        body["expires_at"] = str(expires_at)
    if grant_id is not None:
        body["grant_id"] = int(grant_id)
    if note:
        body["note"] = str(note)
    return call("POST", f"/api/v1/members/{int(member_id)}/credits/extend", body=body)


def lare_member_export(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/export")


# ── Products, Orders & Payments ──────────────────────────────────────────────

def lare_products():
    return call("GET", "/api/v1/products")


def lare_orders(status: str | None = None, page: int = 1):
    return call("GET", "/api/v1/console/orders", query={"status": status, "page": page})


def lare_create_payment_link(member_id: int, product_id: int, mode: str = "link", payment_method: str = "pix"):
    added = call(
        "POST",
        f"/api/v1/members/{int(member_id)}/cart/items",
        body={"product_id": int(product_id), "quantity": 1},
    )
    if not added.get("ok"):
        return added
    return call(
        "POST",
        f"/api/v1/members/{int(member_id)}/cart/checkout",
        body={"mode": mode, "payment_method": payment_method, "channel": "whatsapp"},
    )


# ── Subscriptions & 3-Step Plan Change ───────────────────────────────────────

def lare_subscriptions(user_id: int | None = None, status: str | None = None, page: int = 1):
    return call("GET", "/api/v1/console/subscriptions", query={"user_id": user_id, "status": status, "page": page})


def lare_subscription_pause(subscription_id: int):
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/pause", body={})


def lare_subscription_resume(subscription_id: int):
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/resume", body={})


def lare_subscription_cancel(subscription_id: int):
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/cancel", body={})


def lare_subscription_plan_change_options(subscription_id: int):
    return call("GET", f"/api/v1/console/subscriptions/{int(subscription_id)}/plan-change-options")


def lare_subscription_plan_change_preview(subscription_id: int, product_id: int):
    return call(
        "POST",
        f"/api/v1/console/subscriptions/{int(subscription_id)}/plan-change-preview",
        body={"product": int(product_id)},
    )


def lare_subscription_plan_change(
    subscription_id: int,
    *,
    product_id: int,
    checkout: str,
    expected: dict[str, Any],
    payment_method: int | str | None = None,
):
    body: dict[str, Any] = {"product": int(product_id), "checkout": checkout, "expected": expected}
    if payment_method is not None:
        body["payment_method"] = payment_method
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/plan-change", body=body)


# ── Recurring Session Templates ──────────────────────────────────────────────

def lare_templates(page: int = 1):
    return call("GET", "/api/v1/console/session-templates", query={"page": page, "page_size": 100})


def lare_create_template(
    *,
    activity_id: int,
    room_id: int,
    weekday: int,
    start_time: str,
    duration_minutes: int = 50,
    capacity: int = 6,
    instructor_id: int | None = None,
):
    body: dict[str, Any] = {
        "activity_id": int(activity_id),
        "room_id": int(room_id),
        "weekday": int(weekday),
        "start_time": str(start_time),
        "duration_minutes": int(duration_minutes),
        "capacity": int(capacity),
    }
    if instructor_id is not None:
        body["instructor_id"] = int(instructor_id)
    return call("POST", "/api/v1/console/session-templates", body=body)


def lare_generate_template(template_id: int, date_from: str, date_to: str):
    return call(
        "POST",
        f"/api/v1/console/session-templates/{int(template_id)}/generate",
        body={"date_from": str(date_from), "date_to": str(date_to)},
    )


# ── CMS, White-Label Branding & Public Site ──────────────────────────────────

def lare_cms_pages():
    return call("GET", "/api/v1/console/cms/pages")


def lare_cms_create_page(slug: str, title: str, body: str = "", seo_description: str = "", body_format: str = "markdown"):
    return call(
        "POST",
        "/api/v1/console/cms/pages",
        body={"slug": slug, "title": title, "body": body, "seo_description": seo_description, "body_format": body_format},
    )


def lare_cms_update_page(page_id: int, **fields: Any):
    return call("PATCH", f"/api/v1/console/cms/pages/{int(page_id)}", body=fields)


def lare_cms_publish_page(page_id: int):
    return call("POST", f"/api/v1/console/cms/pages/{int(page_id)}/publish", body={})


def lare_cms_set_theme(default_template: str = "default", custom_css: str = "", tokens: dict[str, str] | None = None):
    """Update white-label theme tokens (`primary`, `logo_url`, `whatsapp`, etc.) and CSS."""
    return call(
        "PUT",
        "/api/v1/console/cms/theme",
        body={"default_template": default_template, "custom_css": custom_css, "tokens": tokens or {}},
    )


def lare_public_studio():
    base, tenant, _ = _client._cfg()
    return _client._raw_request("GET", f"{base}/api/public/studio/{tenant}")


def lare_public_website():
    base, tenant, _ = _client._cfg()
    return _client._raw_request("GET", f"{base}/api/public/website/{tenant}")


# ── Reports ──────────────────────────────────────────────────────────────────

def lare_reports_sales(date_from: str | None = None, date_to: str | None = None):
    return call("GET", "/api/v1/console/reports/sales", query={"date_from": date_from, "date_to": date_to})

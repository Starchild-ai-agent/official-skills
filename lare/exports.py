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
    "lare_reschedule_booking",
    "lare_accept_offer",
    "lare_decline_offer",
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
    "lare_subscription_freeze",
    "lare_subscription_unfreeze",
    "lare_subscription_extend_freeze",
    "lare_subscription_reactivate",
    "lare_subscription_cancel_preview",
    "lare_subscription_policy",
    "lare_update_subscription_policy",
    "lare_subscription_charge_pending",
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
    "lare_member_addresses",
    "lare_add_member_address",
    "lare_member_dependents",
    "lare_add_member_dependent",
    "lare_member_medical_exams",
    "lare_add_member_medical_exam",
    "lare_member_consents",
    "lare_accept_member_consent",
    "lare_revoke_member_consent",
    "lare_anonymize_member",
    "lare_member_cards",
    "lare_add_member_card",
    "lare_services",
    "lare_create_service",
    "lare_update_service",
    "lare_service_slots",
    "lare_appointments",
    "lare_appointment_day_board",
    "lare_book_appointment",
    "lare_confirm_appointment",
    "lare_check_in_appointment",
    "lare_cancel_appointment",
    "lare_reschedule_appointment",
    "lare_gift_cards",
    "lare_create_gift_card",
    "lare_redeem_gift_card",
    "lare_cancel_gift_card",
    "lare_update_booking_consumption",
    "lare_skip_booking_consumption",
    "lare_customize_booking",
    "lare_booking_survey",
    "lare_undo_late_cancel",
    "lare_change_session_room",
    "lare_change_session_level",
    "lare_undo_cancel_session",
    "lare_session_auto_books",
    "lare_create_session_auto_books",
    "lare_room_map_items",
    "lare_set_room_map_items",
    "lare_room_map_legends",
    "lare_set_room_map_legends",
    "lare_loyalty_programs",
    "lare_create_loyalty_program",
    "lare_loyalty_point_types",
    "lare_create_loyalty_point_type",
    "lare_member_loyalty_points",
    "lare_adjust_loyalty_points",
    "lare_redeem_loyalty_points",
    "lare_loyalty_acceptances",
    "lare_accept_loyalty",
    "lare_send_sms",
    "lare_sms_messages",
    "lare_message_contacts",
    "lare_message_senders",
    "lare_whatsapp_templates",
    "lare_create_whatsapp_template",
    "lare_update_whatsapp_template",
    "lare_delete_whatsapp_template",
    "lare_email_domains",
    "lare_add_email_domain",
    "lare_email_dns",
    "lare_apply_email_dns",
    "lare_verify_email_domain",
    "lare_reset_email_dkim",
    "lare_email_mailboxes",
    "lare_create_email_mailbox",
    "lare_update_email_mailbox",
    "lare_delete_email_mailbox",
    "lare_reset_mailbox_password",
    "lare_email_status",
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


def lare_book(session_token: str, user_id: int, spot: str | None = None,
              guest_name: str | None = None, *, skip_notify: bool = False):
    body: dict[str, Any] = {"member_id": int(user_id)}
    if spot:
        body["spot"] = spot
    if guest_name and str(guest_name).strip():
        body["guest_name"] = str(guest_name).strip()
    if skip_notify:
        body["skip_notify"] = True
    return call("POST", f"/api/v1/sessions/{session_token}/bookings", body=body)


def lare_waitlist(session_token: str, user_id: int, *, skip_notify: bool = False):
    body: dict[str, Any] = {"member_id": int(user_id)}
    if skip_notify:
        body["skip_notify"] = True
    return call("POST", f"/api/v1/sessions/{session_token}/waitlist", body=body)


def lare_cancel_booking(booking_token: str, *, skip_notify: bool = False):
    return call("POST", f"/api/v1/bookings/{booking_token}/cancel",
                body={"skip_notify": True} if skip_notify else {})


def lare_reschedule_booking(booking_token: str, session_token: str,
                            spot: str | None = None, *, skip_notify: bool = False):
    body: dict[str, Any] = {"session_token": session_token}
    if spot:
        body["spot"] = spot
    if skip_notify:
        body["skip_notify"] = True
    return call("POST", f"/api/v1/bookings/{booking_token}/reschedule", body=body)


def lare_accept_offer(booking_token: str, *, skip_notify: bool = False):
    return call("POST", f"/api/v1/bookings/{booking_token}/accept",
                body={"skip_notify": True} if skip_notify else {})


def lare_decline_offer(booking_token: str, *, skip_notify: bool = False):
    return call("POST", f"/api/v1/bookings/{booking_token}/decline",
                body={"skip_notify": True} if skip_notify else {})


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


def lare_site_bundle_status():
    """Return site_mode (classic|custom), live_url, published release, drafts, and starter templates."""
    return call("GET", "/api/v1/console/cms/bundles/status")


def lare_site_bundle_init(template: str = "editorial-pilates"):
    """Initialize a custom site draft from a starter template (editorial-pilates, kinetic-studio, zen-sanctuary, blank)."""
    return call("POST", "/api/v1/console/cms/bundles/from-template", body={"template": template})


def lare_site_bundle_read(bundle_id: int, paths: list[str] | None = None):
    """Read text files from a custom site bundle so edits can be incremental."""
    query = {"path": paths} if paths else None
    return call("GET", f"/api/v1/console/cms/bundles/{int(bundle_id)}/files", query=query)


def lare_site_bundle_save(
    files: dict[str, Any],
    *,
    base_bundle_id: int | None = None,
    delete_paths: list[str] | None = None,
    summary: str = "",
    starter_template: str = "custom",
):
    """Upload or incrementally update a custom site draft. Returns preview_url, errors, and warnings."""
    body: dict[str, Any] = {
        "files": dict(files),
        "delete_paths": list(delete_paths or []),
        "summary": summary,
        "starter_template": starter_template,
    }
    if base_bundle_id is not None:
        body["base_bundle_id"] = int(base_bundle_id)
    return call("POST", "/api/v1/console/cms/bundles/draft", body=body)


def lare_site_bundle_submit(bundle_id: int, publish: bool = False):
    """Submit a validated custom site draft for human review (or publish if agent_auto_publish is enabled)."""
    return call("POST", f"/api/v1/console/cms/bundles/{int(bundle_id)}/submit", body={"publish": bool(publish)})


def lare_site_bundle_restore(bundle_id: int):
    """Rollback to a previously published custom site bundle version (requires publish permission)."""
    return call("POST", f"/api/v1/console/cms/bundles/{int(bundle_id)}/restore", body={})


# ── Reports ──────────────────────────────────────────────────────────────────

def lare_reports_sales(date_from: str | None = None, date_to: str | None = None):
    return call("GET", "/api/v1/console/reports/sales", query={"date_from": date_from, "date_to": date_to})


# ── Subscriptions: freeze, reactivate, cancellation policy ──────────────────

def lare_subscription_freeze(subscription_id: int, *, return_at: str, freeze_at: str | None = None,
                             freeze_type: str = "vacation", reason: str = ""):
    body: dict[str, Any] = {"return_at": return_at, "freeze_type": freeze_type, "reason": reason}
    if freeze_at:
        body["freeze_at"] = freeze_at
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/freeze", body=body)


def lare_subscription_unfreeze(subscription_id: int, *, return_at: str | None = None):
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/unfreeze",
                body={"return_at": return_at})


def lare_subscription_extend_freeze(subscription_id: int, *, return_at: str, reason: str = ""):
    return call("PATCH", f"/api/v1/console/subscriptions/{int(subscription_id)}/extend-freeze",
                body={"return_at": return_at, "reason": reason})


def lare_subscription_reactivate(subscription_id: int):
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/reactivate", body={})


def lare_subscription_cancel_preview(subscription_id: int, *, when: str = "now",
                                     reason: str = "", ignore_penalty: bool = False):
    return call("POST", f"/api/v1/console/subscriptions/{int(subscription_id)}/cancel-preview",
                body={"when": when, "reason": reason, "ignore_penalty": bool(ignore_penalty)})


def lare_subscription_policy():
    return call("GET", "/api/v1/console/subscription-policy")


def lare_update_subscription_policy(*, cancel_min_months: int | None = None,
                                    cancel_penalty_percent: int | None = None,
                                    cancel_penalty_cents: int | None = None):
    body: dict[str, Any] = {}
    if cancel_min_months is not None:
        body["cancel_min_months"] = int(cancel_min_months)
    if cancel_penalty_percent is not None:
        body["cancel_penalty_percent"] = int(cancel_penalty_percent)
    if cancel_penalty_cents is not None:
        body["cancel_penalty_cents"] = int(cancel_penalty_cents)
    return call("PATCH", "/api/v1/console/subscription-policy", body=body)


def lare_subscription_charge_pending(*, limit: int = 50):
    return call("POST", "/api/v1/console/subscriptions/charge-pending", body={"limit": int(limit)})


# ── Member profile extras ───────────────────────────────────────────────────

def lare_member_addresses(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/addresses")


def lare_add_member_address(member_id: int, *, label: str = "home", street: str = "", number: str = "",
                            complement: str = "", district: str = "", city: str = "", state: str = "",
                            zip_code: str = "", country: str = "BR", primary: bool = False):
    return call("POST", f"/api/v1/members/{int(member_id)}/addresses", body={
        "label": label, "street": street, "number": number, "complement": complement,
        "district": district, "city": city, "state": state, "zip_code": zip_code,
        "country": country, "primary": bool(primary)})


def lare_member_dependents(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/dependents")


def lare_add_member_dependent(member_id: int, *, first_name: str, last_name: str = "",
                              birth_date: str | None = None, relationship: str = "child",
                              email: str = "", mobile_phone: str = "", notes: str = ""):
    return call("POST", f"/api/v1/members/{int(member_id)}/dependents", body={
        "first_name": first_name, "last_name": last_name, "birth_date": birth_date,
        "relationship": relationship, "email": email, "mobile_phone": mobile_phone, "notes": notes})


def lare_member_medical_exams(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/medical-exams")


def lare_add_member_medical_exam(member_id: int, *, title: str, exam_date: str | None = None,
                                 expires_at: str | None = None, result: str = "", notes: str = "",
                                 file_url: str = ""):
    return call("POST", f"/api/v1/members/{int(member_id)}/medical-exams", body={
        "title": title, "exam_date": exam_date, "expires_at": expires_at, "result": result,
        "notes": notes, "file_url": file_url})


def lare_member_consents(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/consents")


def lare_accept_member_consent(member_id: int, *, kind: str, version: str = "1",
                               channel: str = ""):
    body: dict[str, Any] = {"kind": kind, "version": version}
    if channel:
        body["channel"] = channel
    return call("POST", f"/api/v1/members/{int(member_id)}/consents", body=body)


def lare_revoke_member_consent(member_id: int, consent_id: int):
    return call("DELETE", f"/api/v1/members/{int(member_id)}/consents/{int(consent_id)}")


def lare_anonymize_member(member_id: int):
    """Soft-delete a member: keeps the row/ledger and releases email/CPF/phone/external ids."""
    return call("POST", f"/api/v1/members/{int(member_id)}/anonymize", body={})


def lare_member_cards(member_id: int):
    return call("GET", f"/api/v1/members/{int(member_id)}/cards")


def lare_add_member_card(member_id: int, *, last4: str, gateway_token: str, brand: str = "",
                         holder_name: str = "", expiry_month: int = 0, expiry_year: int = 0,
                         gateway: str = "", is_default: bool = False):
    """Register a tokenized card (never send PAN/CVV to Lare)."""
    return call("POST", f"/api/v1/members/{int(member_id)}/cards", body={
        "last4": last4, "gateway_token": gateway_token, "brand": brand,
        "holder_name": holder_name, "expiry_month": int(expiry_month),
        "expiry_year": int(expiry_year), "gateway": gateway, "is_default": bool(is_default)})


# ── Appointments & Services ─────────────────────────────────────────────────

def lare_services(active: bool | None = None):
    return call("GET", "/api/v1/console/services", query={"active": active, "page_size": 100})


def lare_create_service(*, name: str, duration_minutes: int = 60, price_cents: int = 0,
                        credit_cost: int = 0, capacity: int = 1, description: str = "",
                        room_id: int | None = None, instructor_id: int | None = None,
                        unit_id: int | None = None):
    return call("POST", "/api/v1/console/services", body={
        "name": name, "description": description, "duration_minutes": int(duration_minutes),
        "price_cents": int(price_cents), "credit_cost": int(credit_cost),
        "capacity": int(capacity), "room_id": room_id, "instructor_id": instructor_id,
        "unit_id": unit_id})


def lare_update_service(service_id: int, **fields: Any):
    return call("PATCH", f"/api/v1/console/services/{int(service_id)}", body=fields)


def lare_service_slots(service_id: int, date_value: str):
    return call("GET", f"/api/v1/console/services/{int(service_id)}/slots",
                query={"date": date_value})


def lare_appointments(*, date_from: str | None = None, date_to: str | None = None,
                      service_id: int | None = None, status: str | None = None,
                      user_id: int | None = None, page: int = 1):
    return call("GET", "/api/v1/console/appointments", query={
        "date_from": date_from, "date_to": date_to, "service_id": service_id,
        "status": status, "user_id": user_id, "page": page, "page_size": 100})


def lare_appointment_day_board(date_value: str):
    return call("GET", "/api/v1/console/appointments/day-board", query={"date": date_value})


def lare_book_appointment(service_id: int, starts_at: str, *, user_id: int | None = None,
                          guest_name: str = "", guest_email: str = "", guest_phone: str = "",
                          notes: str = "", instructor_id: int | None = None):
    return call("POST", "/api/v1/console/appointments", body={
        "service_id": int(service_id), "starts_at": starts_at, "user_id": user_id,
        "guest_name": guest_name, "guest_email": guest_email, "guest_phone": guest_phone,
        "notes": notes, "instructor_id": instructor_id})


def lare_confirm_appointment(token: str):
    return call("POST", f"/api/v1/console/appointments/{token}/confirm", body={})


def lare_check_in_appointment(token: str):
    return call("POST", f"/api/v1/console/appointments/{token}/check-in", body={})


def lare_cancel_appointment(token: str, reason: str = ""):
    return call("POST", f"/api/v1/console/appointments/{token}/cancel", body={"reason": reason})


def lare_reschedule_appointment(token: str, starts_at: str, instructor_id: int | None = None):
    return call("POST", f"/api/v1/console/appointments/{token}/reschedule",
                body={"starts_at": starts_at, "instructor_id": instructor_id})


# ── Gift cards ──────────────────────────────────────────────────────────────

def lare_gift_cards(status: str | None = None, user_id: int | None = None, page: int = 1):
    return call("GET", "/api/v1/console/gift-cards", query={
        "status": status, "user_id": user_id, "page": page, "page_size": 100})


def lare_create_gift_card(amount_cents: int, *, recipient_user_id: int | None = None,
                          recipient_name: str = "", recipient_email: str = "", message: str = "",
                          code: str | None = None, expires_at: str | None = None):
    body: dict[str, Any] = {"amount_cents": int(amount_cents), "recipient_user_id": recipient_user_id,
                            "recipient_name": recipient_name, "recipient_email": recipient_email,
                            "message": message, "code": code, "expires_at": expires_at}
    return call("POST", "/api/v1/console/gift-cards", body=body)


def lare_redeem_gift_card(card_id: int, *, amount_cents: int | None = None,
                          user_id: int | None = None, order_id: int | None = None):
    return call("POST", f"/api/v1/console/gift-cards/{int(card_id)}/redeem", body={
        "amount_cents": amount_cents, "user_id": user_id, "order_id": order_id})


def lare_cancel_gift_card(card_id: int):
    return call("POST", f"/api/v1/console/gift-cards/{int(card_id)}/cancel", body={})


# ── Booking extras ──────────────────────────────────────────────────────────

def lare_update_booking_consumption(booking_token: str, credits: int, note: str = ""):
    return call("POST", f"/api/v1/bookings/{booking_token}/consumptions",
                body={"credits": int(credits), "note": note})


def lare_skip_booking_consumption(booking_token: str, note: str = ""):
    return call("POST", f"/api/v1/bookings/{booking_token}/consumption/skip", body={"note": note})


def lare_customize_booking(booking_token: str, custom_fields: dict[str, Any]):
    return call("PATCH", f"/api/v1/bookings/{booking_token}/customize",
                body={"custom_fields": custom_fields})


def lare_booking_survey(booking_token: str, *, rating: int | None = None, comment: str = "",
                        **answers: Any):
    body: dict[str, Any] = {"comment": comment, **answers}
    if rating is not None:
        body["rating"] = int(rating)
    return call("POST", f"/api/v1/bookings/{booking_token}/survey", body=body)


def lare_undo_late_cancel(booking_token: str):
    return call("POST", f"/api/v1/bookings/{booking_token}/undo-late-cancel", body={})


# ── Schedule extras ─────────────────────────────────────────────────────────

def lare_change_session_room(session_id: int, room_id: int):
    return call("POST", f"/api/v1/console/sessions/{int(session_id)}/change-room",
                body={"room_id": int(room_id)})


def lare_change_session_level(session_id: int, level: str):
    return call("POST", f"/api/v1/console/sessions/{int(session_id)}/change-level",
                body={"level": level})


def lare_undo_cancel_session(session_id: int):
    return call("POST", f"/api/v1/console/sessions/{int(session_id)}/undo-cancel", body={})


def lare_session_auto_books(session_id: int):
    return call("GET", f"/api/v1/console/sessions/{int(session_id)}/auto-books")


def lare_create_session_auto_books(session_id: int, user_ids: list[int]):
    return call("POST", f"/api/v1/console/sessions/{int(session_id)}/auto-books",
                body={"user_ids": [int(u) for u in user_ids]})


def lare_room_map_items(room_id: int):
    return call("GET", f"/api/v1/console/rooms/{int(room_id)}/map-items")


def lare_set_room_map_items(room_id: int, items: list[dict[str, Any]]):
    return call("PUT", f"/api/v1/console/rooms/{int(room_id)}/map-items", body={"items": items})


def lare_room_map_legends(room_id: int):
    return call("GET", f"/api/v1/console/rooms/{int(room_id)}/map-legends")


def lare_set_room_map_legends(room_id: int, legends: list[dict[str, Any]]):
    return call("PUT", f"/api/v1/console/rooms/{int(room_id)}/map-legends", body={"legends": legends})


# ── Loyalty ─────────────────────────────────────────────────────────────────

def lare_loyalty_programs(active: bool | None = None):
    return call("GET", "/api/v1/console/loyalty/programs", query={"active": active, "page_size": 100})


def lare_create_loyalty_program(*, name: str, description: str = "",
                                points_per_currency: int = 1,
                                redeem_points_per_currency: int = 100, active: bool = True):
    return call("POST", "/api/v1/console/loyalty/programs", body={
        "name": name, "description": description, "points_per_currency": int(points_per_currency),
        "redeem_points_per_currency": int(redeem_points_per_currency), "active": bool(active)})


def lare_loyalty_point_types(program_id: int | None = None):
    return call("GET", "/api/v1/console/loyalty/point-types",
                query={"program_id": program_id, "page_size": 100})


def lare_create_loyalty_point_type(*, program_id: int, name: str, code: str = "",
                                   points: int = 0, description: str = ""):
    return call("POST", "/api/v1/console/loyalty/point-types", body={
        "program_id": int(program_id), "name": name, "code": code,
        "points": int(points), "description": description})


def lare_member_loyalty_points(user_id: int, program_id: int | None = None):
    return call("GET", f"/api/v1/console/loyalty/members/{int(user_id)}/points",
                query={"program_id": program_id})


def lare_adjust_loyalty_points(user_id: int, program_id: int, points: int, *, note: str = "",
                               reason: str = "adjust", expires_at: str | None = None,
                               point_type_id: int | None = None):
    return call("POST", "/api/v1/console/loyalty/points/adjust", body={
        "user_id": int(user_id), "program_id": int(program_id), "points": int(points),
        "note": note, "reason": reason, "expires_at": expires_at,
        "point_type_id": point_type_id})


def lare_redeem_loyalty_points(user_id: int, program_id: int, points: int, reward: str = ""):
    return call("POST", "/api/v1/console/loyalty/points/redeem", body={
        "user_id": int(user_id), "program_id": int(program_id),
        "points": int(points), "reward": reward})


def lare_loyalty_acceptances(program_id: int | None = None, user_id: int | None = None):
    return call("GET", "/api/v1/console/loyalty/acceptances",
                query={"program_id": program_id, "user_id": user_id})


def lare_accept_loyalty(program_id: int, user_id: int, *, terms_version: str = "1"):
    return call("POST", "/api/v1/console/loyalty/acceptances", body={
        "user_id": int(user_id), "program_id": int(program_id),
        "terms_version": terms_version})


# ── Messaging, WhatsApp templates & email hosting ───────────────────────────

def lare_send_sms(to: str, body: str, sender: str = ""):
    return call("POST", "/api/v1/console/messages/sms", body={"to": to, "body": body, "sender": sender})


def lare_sms_messages(limit: int = 100):
    return call("GET", "/api/v1/console/messages/sms", query={"limit": int(limit)})


def lare_message_contacts(search: str | None = None):
    return call("GET", "/api/v1/console/messages/contacts", query={"search": search})


def lare_message_senders():
    return call("GET", "/api/v1/console/messages/senders")


def lare_whatsapp_templates():
    return call("GET", "/api/v1/console/whatsapp/templates")


def lare_create_whatsapp_template(*, name: str, body: str, language: str = "pt_BR",
                                  category: str = "utility", variables: list[str] | None = None):
    return call("POST", "/api/v1/console/whatsapp/templates", body={
        "name": name, "body": body, "language": language, "category": category,
        "variables": variables})


def lare_update_whatsapp_template(template_id: int, **fields: Any):
    return call("PATCH", f"/api/v1/console/whatsapp/templates/{int(template_id)}", body=fields)


def lare_delete_whatsapp_template(template_id: int):
    return call("DELETE", f"/api/v1/console/whatsapp/templates/{int(template_id)}")


def lare_email_domains():
    return call("GET", "/api/v1/console/email/domains")


def lare_add_email_domain(domain: str, dkim_selector: str = "lare"):
    return call("POST", "/api/v1/console/email/domains",
                body={"domain": domain, "dkim_selector": dkim_selector})


def lare_email_dns(domain_id: int):
    return call("GET", f"/api/v1/console/email/domains/{int(domain_id)}/dns")


def lare_apply_email_dns(domain_id: int):
    return call("POST", f"/api/v1/console/email/domains/{int(domain_id)}/dns/apply", body={})


def lare_verify_email_domain(domain_id: int):
    return call("POST", f"/api/v1/console/email/domains/{int(domain_id)}/verify", body={})


def lare_reset_email_dkim(domain_id: int):
    return call("POST", f"/api/v1/console/email/domains/{int(domain_id)}/dkim/reset", body={})


def lare_email_mailboxes(domain_id: int | None = None):
    return call("GET", "/api/v1/console/email/mailboxes", query={"domain_id": domain_id})


def lare_create_email_mailbox(domain_id: int, local_part: str, *, display_name: str = "",
                              quota_mb: int = 2048):
    return call("POST", "/api/v1/console/email/mailboxes", body={
        "domain_id": int(domain_id), "local_part": local_part,
        "display_name": display_name, "quota_mb": int(quota_mb)})


def lare_update_email_mailbox(mailbox_id: int, **fields: Any):
    return call("PATCH", f"/api/v1/console/email/mailboxes/{int(mailbox_id)}", body=fields)


def lare_delete_email_mailbox(mailbox_id: int):
    return call("DELETE", f"/api/v1/console/email/mailboxes/{int(mailbox_id)}")


def lare_reset_mailbox_password(mailbox_id: int):
    return call("POST", f"/api/v1/console/email/mailboxes/{int(mailbox_id)}/reset-password", body={})


def lare_email_status():
    return call("GET", "/api/v1/console/email/ses-status")

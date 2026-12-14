---
name: lare
version: 1.1.0
description: |
  Lare studio operations platform (system of record): schedule & recurring
  templates, seat maps, bookings & guest bookings, waitlists, check-in/no-show,
  members & credit expiry extensions, monthly subscriptions & 3-step prorated
  plan changes, front-desk/Mercado Pago payment links, Focus NFS-e invoices,
  white-label studio CMS/website, and member self-service portal URLs.
  Prefer the native `angulare_api` tool first when active_source is `lare`;
  use these Python exports for direct Lare API calls or endpoints not wrapped
  in `angulare_api`.
delivery: script
author: starchild
tags: [gym, fitness, studio, lare, booking, attendance, credits, subscriptions, pos, pix, mercadopago, nfse, cms]
metadata:
  starchild:
    skillKey: lare
    requires:
      env: [LARE_API_URL, LARE_TENANT_CODE, LARE_TENANT_API_KEY]
user-invocable: true
disable-model-invocation: false
---

# Lare Studio Operations (v1.1.0)

Real-time read & write operations against Lare (`/api/v1/*`) scoped strictly to
this studio (`LARE_TENANT_CODE`) using the per-tenant key (`LARE_TENANT_API_KEY`).

> **Native tool first**: When `active_source == "lare"`, the `angulare_api` tool
> already wraps reads (`home`, `today`, `agenda`, `clients`, `orders`, `products`,
> `roster`, `seats`, `member_bookings`, `member_credits`, `payment_status`,
> `session_templates`, `cms_pages`, `payment_provider`, `order_payment`, `invoice_status`)
> and writes (`book` with optional `guest_name`, `cancel`, `join_waitlist`, `check_in`,
> `change_spot`, `sale`, `extend_credits`, `create_session`, `update_session`,
> `cancel_session`, `close_session`, `create_template`, `generate_template`,
> `create_product`, `update_product`, `deactivate_product`, `create_activity`,
> `create_room`, `cms_*`, `payment_checkout`, `payment_refund`, `invoice_emit`,
> `invoice_cancel`). Use this script skill only when you need direct Lare endpoints
> (e.g., LGPD export, raw subscription/report endpoints, or batch scripting).

## White-Label Member Self-Service URLs

Give studio clients these white-label URLs (replace `{tenant}` with `LARE_TENANT_CODE`):
- Studio website (short URL): `https://br-lare-public.fly.dev/{tenant}` (redirects to `/site/{tenant}`)
- Member sign-up: `https://br-lare-public.fly.dev/{tenant}/portal/register`
- Member login & self-service portal: `https://br-lare-public.fly.dev/{tenant}/portal/login`
- Public order payment page: `https://br-lare-public.fly.dev/pay/{order_public_token}`

Members can self-register, book/cancel/waitlist classes, buy packages/plans via
Mercado Pago, view orders/receipts, and pause/resume/cancel/switch monthly plans.

## How to Call

```bash
python3 - <<'EOF'
import sys, json
sys.path.insert(0, "/data/workspace/skills/lare")
from exports import lare_sessions, lare_find_members

print(json.dumps(lare_sessions(), indent=2, ensure_ascii=False)[:1500])
print(json.dumps(lare_find_members("Ana"), indent=2, ensure_ascii=False)[:1500])
EOF
```

Every function returns `{"ok": True, "data": ...}` or `{"ok": False, "status": ..., "error": ...}`.

## Functions

### Schedule, Bookings & Waitlist
- `lare_sessions(date_value=None, *, date_from=None, date_to=None)` — List sessions (`YYYY-MM-DD`)
- `lare_session_detail(session_token)` — Seats, capacity, and booking roster
- `lare_book(session_token, user_id, spot=None, guest_name=None)` — Book a member (or extra seat for a friend with `guest_name`, spending 1 credit)
- `lare_waitlist(session_token, user_id)` — Join waitlist on full session
- `lare_cancel_booking(booking_token)` — Cancel booking (auto-refunds credit inside window & offers spot to waitlist)
- `lare_check_in(booking_token)` / `lare_no_show(booking_token)` / `lare_change_spot(booking_token, spot)`
- `lare_templates()` / `lare_create_template(activity_id, room_id, weekday, start_time, ...)` / `lare_generate_template(template_id, date_from, date_to)`

### Members, Credits & LGPD
- `lare_find_members(search="", page=1)` — Search members (includes `credits` & `checkins_total`)
- `lare_member_detail(member_id)` / `lare_member_bookings(member_id)`
- `lare_member_credits(member_id)` — List credit grants and expiry dates
- `lare_extend_credits(member_id, *, days=None, expires_at=None, grant_id=None, note="")` — Extend active or recently expired credit grant
- `lare_member_export(member_id)` — LGPD personal data export

### Sales, Subscriptions & 3-Step Plan Change
- `lare_products()` / `lare_orders(status=None, page=1)` / `lare_reports_sales(date_from=None, date_to=None)`
- `lare_create_payment_link(member_id, product_id, mode="link", payment_method="pix")` — Add to cart and checkout (`/cart/checkout`)
- `lare_subscriptions(user_id=None, status=None)` — List subscriptions
- `lare_subscription_pause(id)` / `lare_subscription_resume(id)` / `lare_subscription_cancel(id)`
- `lare_subscription_plan_change_options(id)` / `lare_subscription_plan_change_preview(id, product_id)` / `lare_subscription_plan_change(id, product_id=..., checkout=..., expected=...)`

### CMS & White-Label Branding
- `lare_cms_pages()` / `lare_cms_create_page(slug, title, body="", seo_description="", body_format="markdown")` / `lare_cms_update_page(page_id, **fields)` / `lare_cms_publish_page(page_id)`
- `lare_cms_set_theme(default_template="default", custom_css="", tokens={"primary": "#...", "logo_url": "...", "whatsapp": "+55..."})`
- `lare_public_studio()` / `lare_public_website()`

### Storefront data (native `angulare_api` actions)

The public website reads Lare directly. When `active_source == "lare"`, these
native tool actions expose the same data so you can build pages and curate
social proof without shelling out to the skill:

- `action=schedule` — `date_from`, `date_to` (`YYYY-MM-DD`), `activity_id`, `room`, `limit`;
  returns sessions with activity / room / instructor, `booked` and `capacity`.
- `action=staff` — instructors, rooms and activities with details.
- `action=reviews` — storefront reviews (`author_name`, `rating`, `comment`, `published`).
- `action=create_review` — `author_name`, `rating` (1-5), `comment`, `confirm=true`;
  published reviews feed the testimonials block.

Notes: `agenda` is the 7-day operational mirror, `schedule` is the full range
read. `create_review` is a write: only use real guest words, and unpublish
(`published=false`) instead of deleting when in doubt.

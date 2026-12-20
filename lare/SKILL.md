---
name: lare
version: 1.6.0
description: |
  Lare studio operations platform (system of record): schedule & recurring
  templates, seat maps, bookings & guest bookings, waitlists, check-in/no-show,
  members, credit expiry, monthly subscriptions (pause/resume/freeze custom
  dates/reactivate/cancel policy/plan changes/charge pending), services &
  appointments (availability slots, book/confirm/check-in/cancel/reschedule),
  member profile extras (addresses, dependents, medical exams, consents, saved
  cards), gift cards, booking extras (consumption/survey/custom fields/undo
  late cancel), schedule extras (change room/level, undo cancel, auto-books,
  room map items/legends), loyalty points & programs, SMS/WhatsApp templates,
  email hosting (domains/DNS/DKIM/mailboxes), front-desk/Mercado Pago payment
  links, Focus NFS-e invoices, white-label studio CMS/website, and member
  self-service portal URLs. Prefer the native `angulare_api` tool first when
  active_source is `lare`; use these Python exports for direct Lare API calls
  or endpoints not wrapped in `angulare_api`.
delivery: script
author: starchild
tags: [gym, fitness, studio, lare, booking, attendance, credits, subscriptions, freeze, appointments, services, members, giftcards, loyalty, pos, pix, mercadopago, nfse, cms, sms, whatsapp, email]
metadata:
  starchild:
    skillKey: lare
    requires:
      env: [LARE_API_URL, LARE_TENANT_CODE, LARE_TENANT_API_KEY]
user-invocable: true
disable-model-invocation: false
---

# Lare Studio Operations (v1.4.0)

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
> `create_room`, `cms_*`, `site_bundle_*`, `payment_checkout`, `payment_refund`, `invoice_emit`,
> `invoice_cancel`). Use this script skill only when you need direct Lare endpoints
> (e.g., LGPD export, raw subscription/report endpoints, or batch scripting).

## Custom White-Label Websites (Static Site Bundles + Live Widgets)

You can design and iterate on a completely bespoke website for the studio (HTML, CSS, custom interactive JS widgets, or a starter template) without being restricted to fixed CMS sections.

Workflow (always draft-first):
1. Inspect current state with `angulare_api(action="site_bundle_status")` (shows `site_mode`, live release, pending drafts, and 5 curated layout archetypes: `atelier-noir` editorial left-rail + ledger, `volt-club` dark Bento + cost calculator, `sora-sanctuary` organic capsule nav + breathing orb, `solaris-os` spatial glass app-dock, and `blank` minimal canvas).
2. Start from a template with `site_bundle_init(fields={"template": "atelier-noir"})` OR build a completely original multi-file site from scratch (`index.html`, `styles.css`, custom interactive JS widgets). You are NOT restricted to the starter layout — design freely to match the studio owner's taste.
3. Upload full or incremental edits with `site_bundle_save(fields={"base_bundle_id": ..., "files": {"index.html": "...", "widgets/finder.js": "..."}, "summary": "..."})`. Inspect returned `errors` and `warnings` and fix any issues.
4. Define `:root { --lare-bg; --lare-fg; --lare-surface; --lare-accent; --lare-accent-fg; --lare-muted; --lare-border; --lare-radius; --lare-font; }` in `styles.css` (or `brand.json`) so that when published, the studio's **member login / register / portal pages automatically match the exact site visual style**.
5. Submit for owner approval with `site_bundle_submit(bundle_id=...)` and share the returned isolated `preview_url` (`https://br-lare-sites.fly.dev/__preview/.../`). Direct publishing by the agent is blocked unless the owner turns on `Allow Pluto to publish without approval` in **Lare → Website**.
6. If the owner already has an external website (WordPress, Webflow, Framer, Wix) and only wants live Lare widgets embedded, give them the `<lare-schedule>` / `<lare-pricing>` / `<lare-instructors>` / `<lare-reviews>` / `<lare-form>` + `<script defer src="https://br-lare-public.fly.dev/sdk/lare-widgets.v1.js" ...>` embed snippet (also available under **Lare → Website → Embed Widgets**).

Rules for custom sites:
- **Never hardcode live classes, prices, instructors, or reviews.** Load the official SDK (`<script defer src="https://br-lare-public.fly.dev/sdk/lare-widgets.v1.js" data-tenant="{code}" data-api="https://br-lare-api.fly.dev" data-portal="https://br-lare-public.fly.dev" data-locale="pt-BR"></script>`) and either drop in official Web Components (`<lare-schedule>`, `<lare-pricing>`, `<lare-instructors>`, `<lare-reviews>`, `<lare-form slug="...">`) or render custom UI from `window.Lare.{studio,sessions,products,instructors,rooms,reviews,formSchema,submitForm}`.
- **Never build custom login or card/Pix payment forms.** Link booking/checkout buttons to `book_url` / `buy_url` or `window.Lare.portalUrl()` on the trusted `br-lare-public` origin.
- **Never embed secrets or internal URLs** (`LARE_SERVICE_TOKEN`, `X-Tenant-Key`, JWTs, `.internal`); the validator blocks them automatically.

## White-Label Member Self-Service URLs

Give studio clients these white-label URLs (replace `{tenant}` with `LARE_TENANT_CODE`):
- Studio website (short URL): `https://br-lare-public.fly.dev/{tenant}` (redirects to `/site/{tenant}`)
- Member sign-up: `https://br-lare-public.fly.dev/{tenant}/portal/register`
- Member login & self-service portal: `https://br-lare-public.fly.dev/{tenant}/portal/login`
- Public order payment page: `https://br-lare-public.fly.dev/pay/{order_public_token}`

Members can self-register, book/cancel/waitlist classes, buy packages/plans via
Mercado Pago, view orders/receipts, manage addresses/dependents/exams/consents,
book services/appointments, use loyalty points and gift cards, and
pause/freeze/resume/cancel/switch monthly plans.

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
- `lare_book(session_token, user_id, spot=None, guest_name=None, skip_notify=False)` — Book a member (or extra seat for a friend with `guest_name`, spending 1 credit)
- `lare_waitlist(session_token, user_id, skip_notify=False)` — Join waitlist on full session
- `lare_cancel_booking(booking_token, skip_notify=False)` — Cancel booking (auto-refunds credit inside window & offers spot to waitlist)
- `lare_reschedule_booking(booking_token, session_token, spot=None, skip_notify=False)` / `lare_accept_offer(booking_token, skip_notify=False)` / `lare_decline_offer(booking_token, skip_notify=False)`
- `skip_notify=True` suppresses Lare's outbox notification for that action only; audit/integration webhooks still emit, and waitlist promotion for another member still notifies that member. Use it when Pluto itself is sending the customer message.
- `lare_check_in(booking_token)` / `lare_no_show(booking_token)` / `lare_change_spot(booking_token, spot)`
- `lare_templates()` / `lare_create_template(activity_id, room_id, weekday, start_time, ...)` / `lare_generate_template(template_id, date_from, date_to)`

### Members, Credits & LGPD
- `lare_find_members(search="", page=1)` — Search members (includes `credits` & `checkins_total`)
- `lare_member_detail(member_id)` / `lare_member_bookings(member_id)` — Detail includes `birth_date`, `gender`, `notes`, `tags`, `acquisition_source`, `checkins_total`, `last_seen_at`, `cpf`
- `lare_member_credits(member_id)` — List credit grants and expiry dates
- `lare_extend_credits(member_id, *, days=None, expires_at=None, grant_id=None, note="")` — Extend active or recently expired credit grant
- `lare_member_consents(member_id)` / `lare_accept_member_consent(member_id, *, kind, version="1", channel="")` / `lare_revoke_member_consent(member_id, consent_id)` — LGPD consents. `kind` is `terms|privacy|marketing|image|data_processing`; `marketing` requires `channel` in `email|whatsapp|sms`, other kinds must omit it. Re-accepting revokes only the previous active consent for the same `kind+channel`.
- `lare_anonymize_member(member_id)` — Soft-delete/anonymize a member: keeps the row and history, releases email/CPF/phone/external/aggregator ids so the same person can register again. No hard delete exists.
- `lare_member_export(member_id)` — LGPD personal data export

### Sales, Subscriptions & 3-Step Plan Change
- `lare_products()` / `lare_orders(status=None, page=1)` / `lare_reports_sales(date_from=None, date_to=None)`
- `lare_create_payment_link(member_id, product_id, mode="link", payment_method="pix")` — Add to cart and checkout (`/cart/checkout`)
- `lare_subscriptions(user_id=None, status=None)` — List subscriptions
- `lare_subscription_pause(id)` / `lare_subscription_resume(id)` / `lare_subscription_cancel(id)`
- `lare_subscription_freeze(id, return_at=..., freeze_at=..., freeze_type="vacation", reason="")` / `lare_subscription_unfreeze(id)` / `lare_subscription_extend_freeze(id, return_at=...)` — custom-date freeze windows (cycle shifts by frozen days)
- `lare_subscription_reactivate(id)` / `lare_subscription_cancel_preview(id, when="now"|"end_of_cycle")`
- `lare_subscription_policy()` / `lare_update_subscription_policy(...)` / `lare_subscription_charge_pending()`
- `lare_subscription_plan_change_options(id)` / `lare_subscription_plan_change_preview(id, product_id)` / `lare_subscription_plan_change(id, product_id=..., checkout=..., expected=...)`

### Member profile extras
- `lare_member_addresses(id)` / `lare_add_member_address(id, ...)`
- `lare_member_dependents(id)` / `lare_add_member_dependent(id, first_name=..., ...)`
- `lare_member_medical_exams(id)` / `lare_add_member_medical_exam(id, title=..., ...)`
- `lare_member_consents(id)` / `lare_accept_member_consent(id, kind="terms"|"privacy"|"marketing"|"image")`
- `lare_member_cards(id)` / `lare_add_member_card(id, last4=..., gateway_token=...)` — tokenized card reference only, never send PAN/CVV

### Services & Appointments (Angulare parity)
- `lare_services()` / `lare_create_service(name=..., duration_minutes=60, price_cents=..., credit_cost=0, capacity=1, ...)` / `lare_update_service(id, ...)`
- `lare_service_slots(service_id, "YYYY-MM-DD")` / `lare_appointments(...)` / `lare_appointment_day_board("YYYY-MM-DD")`
- `lare_book_appointment(service_id, starts_at, user_id=...|guest_name=...)` / `lare_confirm_appointment(token)` / `lare_check_in_appointment(token)` / `lare_cancel_appointment(token, reason=...)` / `lare_reschedule_appointment(token, starts_at)`

### Gift cards
- `lare_gift_cards()` / `lare_create_gift_card(amount_cents, recipient_user_id=..., recipient_name=..., message=...)`
- `lare_redeem_gift_card(card_id, amount_cents=..., user_id=..., order_id=...)` / `lare_cancel_gift_card(card_id)`

### Booking & schedule extras
- `lare_update_booking_consumption(token, credits)` / `lare_skip_booking_consumption(token)` / `lare_customize_booking(token, {"field": "value"})` / `lare_booking_survey(token, rating=5, comment="...")` / `lare_undo_late_cancel(token)`
- `lare_change_session_room(session_id, room_id)` / `lare_change_session_level(session_id, level)` / `lare_undo_cancel_session(session_id)`
- `lare_session_auto_books(session_id)` / `lare_create_session_auto_books(session_id, [user_ids])`
- `lare_room_map_items(room_id)` / `lare_set_room_map_items(room_id, [...])` / `lare_room_map_legends(room_id)` / `lare_set_room_map_legends(room_id, [...])`

### Loyalty
- `lare_loyalty_programs()` / `lare_create_loyalty_program(name=..., points_per_currency=1, redeem_points_per_currency=100)`
- `lare_loyalty_point_types(program_id)` / `lare_create_loyalty_point_type(program_id=..., name=..., points=...)`
- `lare_member_loyalty_points(user_id, program_id)` / `lare_adjust_loyalty_points(user_id, program_id, points, note=...)` / `lare_redeem_loyalty_points(user_id, program_id, points, reward=...)`
- `lare_loyalty_acceptances()` / `lare_accept_loyalty(program_id, user_id, terms_version="1")`

### Messaging, WhatsApp templates & email hosting
- `lare_message_senders()` / `lare_message_contacts(search=...)` / `lare_send_sms(to, body, sender="")` / `lare_sms_messages()`
- `lare_whatsapp_templates()` / `lare_create_whatsapp_template(name=..., body=..., language="pt_BR", ...)` / `lare_update_whatsapp_template(id, ...)` / `lare_delete_whatsapp_template(id)`
- `lare_email_domains()` / `lare_add_email_domain(domain)` / `lare_email_dns(id)` / `lare_apply_email_dns(id)` / `lare_verify_email_domain(id)` / `lare_reset_email_dkim(id)`
- `lare_email_mailboxes(domain_id)` / `lare_create_email_mailbox(domain_id, local_part, ...)` / `lare_update_email_mailbox(id, ...)` / `lare_delete_email_mailbox(id)` / `lare_reset_mailbox_password(id)` / `lare_email_status()`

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

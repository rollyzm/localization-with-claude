# Terminology and translation memory

The main SKILL.md safety and scope rules take precedence. Common UI terms for the target language are
in the locale pack, section 9, with deeper glossaries in its folder; example:
[Turkish](../locales/tr/terminology.md).

# Common UX terminology

Prefer one consistent mapping per concept across the product. Start from, in order: the project's
approved glossary, the locale pack's terms, platform conventions. Typical concepts to fix early:

```text
Account, Address, Amount, Appointment, Cart, Category, Checkout, City, Country, Customer,
Description, Discount, Favorites, Help, Language, Location, Message, Notification, Order,
Payment, Phone, Price, Privacy Policy, Quantity, Review, Service, Status,
Terms and Conditions, Total, Username, Verify
```

Context overrides dictionary mappings.

---

# Do not translate

Unless explicitly requested, preserve:

```text
brand names
company names
API names
package names
framework names
third-party services
technical protocol names
OAuth
Firebase
OneSignal
AdMob
Google
Apple
Stripe
PayPal
UUIDs
URLs
email addresses
```

---

# Translation memory

During a project, maintain an internal terminology map, e.g.:

```text
Subscription -> <one chosen target term>
Plan -> <one chosen target term>
Credits -> <one chosen target term>
Driver -> <one chosen target term>
```

Use the same translation everywhere unless context requires otherwise. Before finalizing, search for
inconsistent alternatives.

---

## Domain overlays
Choose by actual meaning; existing approved glossary takes precedence. Store product-specific decisions, context and intentional exceptions, not a global search/replace map. Domains where terms need a deliberate choice:

| Domain | Terms / checks |
|---|---|
| Ride-hailing / transfer | Driver, Rider, Trip, Pickup, Drop-off, Fare, Wallet, Commission, Payout, Booking. Distinguish request, accepted, assigned, canceled and completed. |
| ERP/MES / CNC | Work order, Operation, Setup, Scrap, Downtime, Lot, Traceability, Subcontracting, OEE. Preserve machine codes, part numbers, tolerances, units and technical terms. |
| Fishing / sports | Catch, Species, Leaderboard, Badge, Spot; scientific Latin names unchanged; verify species vernacular names, measurement units and rules. |
| Appointment | Appointment, Slot, Staff, Service, Reschedule; distinguish cancellation and no-show. |
| Invitation | RSVP, Venue, Guest; preserve names, addresses and actual event time; avoid dynamic inflection errors. |
| SMS / AI / voice | Credit, Message segment, Verification code, token (technical), response, Voice, transcription. Validate billing/segment and pronunciation. |
| E-commerce / SaaS | Checkout, Subscription, Plan, Refund, Balance, Invoice, Workspace; distinguish payment vs order vs fulfillment states. |

For each term capture source, preferred target term, context, alternate permitted cases, prohibited variants, owner/review status. Use assets/terminology.json (Turkish example entries) as a starter format, not an authoritative dictionary. Search inconsistent alternatives only in display contexts; never rename code or database identifiers.

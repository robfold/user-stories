# After: bounded appointment analysis

This example transforms the [vague request](before.md) without pretending that
missing product decisions or user research already exist.

## Decision labels

- **Confirmed input fact** — stated in the request.
- **Neutral decision prompt** — a question that leaves the decision and outcome
  unselected until an authorized product owner decides.
- **Unresolved question** — must remain open until an authorized product owner
  answers it.

## Product outcome candidate

**Candidate framing — unconfirmed:** Define a coherent customer outcome across
viewing open times, choosing a slot, the agreed meaning of `book`, and a defined
user-visible result. This organizes the conversation; it is not evidence of the
customer's job, goal, or value.

The input confirms only that customers should see open times, choose a slot, and
`book it`. It does not define what `book` does or which result follows. The exact
semantics of `book` remain unresolved; an assumption or candidate label would
not authorize a replacement action.

## Actors and jobs

| Named actor | Requested behavior | Evidence status |
| --- | --- | --- |
| Customer | See open times, choose a slot, and `book it` | **Confirmed input wording**; the actor's job and value, plus the behavior and outcome of `book`, are unresolved |
| Staff member | A dashboard related to appointments is requested | **Confirmed feature request**, but the staff goal, permissions, decisions, workflow, and value are unresolved |

No demographic persona, emotional outcome, demand evidence, or observed user
behavior is claimed.

## Chronological story map

| Release status | Find a time | Choose | `Book` | Learn the result | Manage later |
| --- | --- | --- | --- | --- | --- |
| Confirmed path | view open times | choose a slot | source says `book it`; semantics unresolved | result undefined | payment, reminders, cancellation, and staff dashboard requested; rules unknown |
| **No release slice yet** | confirmed viewing behavior | source wording confirmed; goal and result incomplete | `[booking semantics needed]` | `[user-visible result needed]` | keep at map, unvalidated-candidate, or evidence-linked enabling-work level |

## Confirmed path and unresolved endpoints

The confirmed path is `view open times → choose one open time`. The source then
says to `book it`, but it does not define the action that phrase authorizes or
the result the customer should observe.

No release slice is ready until the booking semantics and user-visible result
are confirmed. Payment, reminders, cancellation, and the
staff dashboard remain map-level requests. A supporting component can become
enabling work only after confirmed user value identifies what it enables.

## Confirmed behavior inventory — no user stories ready

- **B-1 — Confirmed input behavior:** Customers should see open times.
- **B-2 — Confirmed input behavior:** Customers should choose a slot.
- **B-3 — Confirmed source wording; semantics unresolved:** Customers should
  `book it`.

These statements preserve named behavior without adding a purpose. No user
story is ready because the actor goal and value remain unconfirmed; `book` and
the resulting observable ending are also unresolved.

### Neutral decision prompts — not user stories yet

- **C-1 — Neutral decision prompt:** What customer job, progress, or value would
  make the viewing and choosing behaviors useful?
- **C-2 — Neutral decision prompt:** What action does `book` perform?
- **C-3 — Neutral decision prompt:** What user-visible result follows `book`?

C-1 through C-3 expose decisions without selecting one. None is a user story or
a release slice because the actor goal, value, and observable ending are not all
confirmed.

## Observable acceptance examples

No Given/When/Then example is ready for the named capabilities until their
observable outputs are confirmed. In particular, the named
viewing capability does not authorize an acceptance example with invented
times, matching rules, or visible results.

## Confirmed facts, assumptions, and unresolved questions

### Confirmed input facts

- The requested product is an appointment web app for customers and staff.
- A confirmation, payment, reminders, cancellation, and a staff dashboard were
  named as desired features, but their behavior and policy were not supplied.
- Frontend, API, database, authentication, notifications, and payment integration
  were named as technical components. They remain unvalidated solution candidates,
  engineering inputs, or constraints, not substitute user stories. Link a component
  as enabling work only after a specific story or outcome and its user value are
  confirmed.

### Assumptions

- **Assumption boundary:** No booking-semantics or user-visible-result option has
  been selected.

### Unresolved questions

- **Booking semantics:** What action does `book` perform, and what user-visible
  result follows?
- **Processing path:** Which processing rules apply, and how is the result
  returned to the customer?
- **Duplicate policy:** What counts as a duplicate use of `book`, and what
  observable result should follow?
- **Closed-slot policy:** What should happen if the selected time closes during
  `book`?
- **Network-recovery policy:** After a network failure during `book`, what should
  the customer observe, and what remains known?
- **Confirmation status:** What does confirmation mean, and what should the
  customer observe?
- **Payment policy:** When is payment required, and how does it relate to `book`
  and confirmation?
- **Cancellation policy:** Who may cancel, until when, and what observable result
  follows?

No release slice is ready until the booking semantics and user-visible result are
confirmed by an authorized decision.

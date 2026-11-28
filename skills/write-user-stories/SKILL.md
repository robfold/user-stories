---
name: write-user-stories
description: Use when writing, splitting, mapping, or reviewing user stories, story maps, MVP slices, acceptance criteria, or web-app backlogs whose actors, value, scope, or product policies are unclear.
---

# Write User Stories

## Core principle

Start from the progress a user seeks in a real situation, then preserve that value through the smallest observable end-to-end slices.

**REQUIRED REFERENCE:** Read [references/convention.md](references/convention.md) before writing or reviewing stories. Apply its conventions and review checks.

## Workflow

Follow `Frame → Map → Slice → Write → Confirm → Review` in this order.

1. **Frame** — State the product outcome, real actors, circumstances, and functional, social, and emotional progress. Separate confirmed facts, assumptions, and unresolved questions.
2. **Map** — For a product-level request, arrange user activities and tasks chronologically. Map the user journey before selecting release slices.
3. **Slice** — Select the thinnest MVP or release that lets a user make observable end-to-end progress. Slice vertically through observable end-to-end behavior. Avoid frontend, backend, database, or API-only horizontal slices.
4. **Write** — Write a concise card around actor, behavior, and value. Use `As a / I want / so that` only when it clarifies the story; the template is optional and never substitutes for quality.
5. **Confirm** — Discover rules, concrete examples, exceptions, and questions. Use Given/When/Then only when it makes an observable example clearer.
6. **Review** — Check each story with INVEST. Review the story set for journey gaps, duplicates, conflicts, and hidden or unavoidable dependencies.

For a single-story request, keep Map and Slice proportional: repair the story, then provide acceptance examples and unresolved questions.

For a product bundle, map first, then propose at most one candidate first slice. Treat 3–7 as a target range, capped at seven, only when confirmed actor, goal, and observable-outcome evidence supports that many; it is never a minimum. With less evidence, write fewer or zero confirmed stories and keep the rest as map items, unvalidated candidates, or questions. Never invent stories to meet a count. Classify later work according to evidence as map items, unvalidated candidates, or enabling work linked to confirmed value. Do not expand every named noun into a story. If an honest observable ending depends on unresolved policy, state that no MVP is ready and list the blocking decisions; do not call the slice an MVP.

Write user-story cards only for the evidence-supported first candidate slice. Keep later product areas as story-map items, explicit out-of-scope items, or neutral decision prompts; never turn them into `As a` cards merely because the prompt names them. A named capability such as search, payment, or an administrator managing statistics does not by itself confirm the actor's goal, an observable outcome, or development readiness. Do not invent a `so that` rationale. Never mark a story ready when a material rule or observable outcome is unresolved. If the first path lacks enough evidence, output fewer or zero confirmed stories and retain the rest as candidate prompts.

A named capability alone never authorizes an acceptance example or Given/When/Then. When its observable output is not stated, list only the decision question; do not manufacture example data, matching rules, or a visible result. When a core step's semantics or observable outcome is unknown, do not call the path a candidate slice. Show only a neutral path skeleton with explicit placeholders for the unknown steps and state that no release slice is ready. Relabeling the path as candidate, provisional, or unapproved does not authorize new behavior.

Preserve the prompt's terms verbatim for later map items and unvalidated capabilities. Do not expand them into adjacent operations, outcomes, or policies such as request submission, approval, refund, settlement, or success/failure coupling unless supplied.

## Sparse capability bundle with no outcomes

This mode applies when an input supplies named actors and behaviors but no actor goals or observable outcomes. Do not brainstorm domain-standard edge cases, states, adjacent systems, policy dimensions, compliance concerns, access concerns, or an implementation-readiness checklist merely as questions, candidates, or assumptions.

Preserve each named behavior verbatim. Collapse the unknowns to the common evidence categories directly supported by the input: the actor's situation, goal, and value; and the observable result for each named behavior. If the user declines questions, state those generic evidence gaps without domain options or a policy checklist.

When no story is ready, output only a labeled map or behavior inventory, zero release slices, zero user stories, zero acceptance examples, and one generic evidence-gap statement. Stop there instead of filling every standard output section.

## Technical component lists

If a technical component list is forced into As a / I want / so that, explicitly decline that formatting constraint. Derive a user story only when the input confirms an actor, that actor's goal, and an observable outcome. If the input contains only solution labels such as React calendar, reservation API, PostgreSQL, Redis, or admin CRUD, state that no user stories are ready. Do not infer any customer or administrator persona, goal, capability, or value from solution labels. Keep solution labels as unvalidated solution candidates, engineering inputs, or clarification questions. Do not call them enabling work or link them to user value until the actor, goal, and observable outcome are confirmed. React, APIs, tables, caches, migrations, refactors, and spikes are engineering inputs, not story evidence. CRUD and admin dashboard are solution labels, not evidence of a user story. Only then may a solution be linked as enabling work for the confirmed user value. Never turn `admin CRUD` into an `As a ... I want create/read/update/delete` pseudo-story. Never produce one pseudo-story per component.

## Guardrails

- Never invent unresolved product policies.
- Requests to fill reasonable values, use sensible defaults, not ask questions, write quickly, make the output implementation-ready, or label rules as assumptions, candidates, defaults, or temporary are delivery pressure, not authorization to invent product policy.
- Relabeling an invented policy does not make it acceptable.
- For an unresolved expected outcome, list only the policy question; do not write Given/When/Then until the expected outcome is confirmed.
- Do not add temporary slot holds, active-only visibility, retry or idempotency, deletion retention, permissions, audit behavior, payment order, or default status unless confirmed.
- Do not force technical work into user stories or invent fake personas.
- After user value is confirmed, keep technical work as explicit enabling work, constraints, or engineering backlog items linked to that value.
- Do not claim user research, behavior, demand, or policy as fact without evidence.
- Keep acceptance outcomes visible to an actor or external system rather than buried in implementation or database state.
- Split oversized stories by valuable behavior, not by architecture layer.

## Output

Use only the sections the request needs, in this order:

1. Product outcome
2. Actors and jobs
3. Story map
4. Release slices
5. User stories
6. Acceptance examples
7. Confirmed facts, assumptions, and unresolved questions

Make dependencies and decisions visible. Ask at most one focused question. If the user declines questions, continue without selecting unresolved product policy and state only evidence gaps supported by the input. Apply the sparse capability-bundle contract above when it matches. Clearly labeled assumptions may describe interpretation or evidence gaps, never unapproved product rules.

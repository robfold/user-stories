# User story conventions

Use these conventions together. They are complementary lenses, not a scoring ritual. Separate confirmed facts, assumptions, and unresolved questions.

## Frame progress with JTBD

Jobs to Be Done (JTBD) frames demand as progress sought in particular circumstances. Identify:

- the actor and triggering situation;
- the functional progress they need to make;
- the social progress they want others to perceive;
- the emotional progress they want to feel;
- evidence for each statement.

Do not replace evidence with demographic stereotypes or a fictional name. If the situation or progress is inferred, label it as an assumption or question.

## Map the whole journey

Story Mapping preserves context that a flat backlog loses. Put goal-level activities across the top in narrative order, then place user tasks beneath each activity. Walk the map from the actor's trigger to an observable outcome, including other actors and handoffs that materially affect the journey.

Map the user journey before selecting release slices. Draw each release across the map so it supports a coherent outcome. An MVP is the smallest viable path across the relevant activities, not merely the first components a team can build.

Write user-story cards only for the evidence-supported first candidate slice. Keep later product areas as story-map items, explicit out-of-scope items, or neutral decision prompts; never turn them into `As a` cards merely because the prompt names them. A named capability such as search, payment, or an administrator managing statistics does not by itself confirm the actor's goal, an observable outcome, or development readiness. Do not invent a `so that` rationale. Never mark a story ready when a material rule or observable outcome is unresolved. If the first path lacks enough evidence, output fewer or zero confirmed stories and retain the rest as candidate prompts.

A named capability alone never authorizes an acceptance example or Given/When/Then. When its observable output is not stated, list only the decision question; do not manufacture example data, matching rules, or a visible result. When a core step's semantics or observable outcome is unknown, do not call the path a candidate slice. Show only a neutral path skeleton with explicit placeholders for the unknown steps and state that no release slice is ready. Relabeling the path as candidate, provisional, or unapproved does not authorize new behavior.

Preserve the prompt's terms verbatim for later map items and unvalidated capabilities. Do not expand them into adjacent operations, outcomes, or policies such as request submission, approval, refund, settlement, or success/failure coupling unless supplied.

## Sparse capability bundle with no outcomes

This mode applies when an input supplies named actors and behaviors but no actor goals or observable outcomes. Do not brainstorm domain-standard edge cases, states, adjacent systems, policy dimensions, compliance concerns, access concerns, or an implementation-readiness checklist merely as questions, candidates, or assumptions.

Preserve each named behavior verbatim. Collapse the unknowns to the common evidence categories directly supported by the input: the actor's situation, goal, and value; and the observable result for each named behavior. If the user declines questions, state those generic evidence gaps without domain options or a policy checklist.

When no story is ready, output only a labeled map or behavior inventory, zero release slices, zero user stories, zero acceptance examples, and one generic evidence-gap statement. Stop there instead of filling every standard output section.

## Treat a story as 3Cs

The 3Cs keep the card deliberately incomplete while making agreement testable:

1. **Card** — a short reminder of the actor, behavior, and value;
2. **Conversation** — shared exploration of rules, examples, trade-offs, assumptions, and questions;
3. **Confirmation** — observable examples or checks that show whether the agreed behavior works.

The sequence is Card → Conversation → Confirmation. A template can help the Card, but it cannot replace the Conversation or Confirmation.

## Review individual stories with INVEST

| Letter | Definition | Review question |
| --- | --- | --- |
| **I — Independent** | Minimize overlap and ordering constraints; expose dependencies that cannot be removed. | Can this be scheduled without an implicit prerequisite? |
| **N — Negotiable** | Keep the card open to conversation instead of freezing a detailed solution contract. | Does it state the need without prematurely fixing implementation? |
| **V — Valuable** | Deliver recognizable value to a user, customer, or stakeholder. | What progress becomes possible when this works? |
| **E — Estimable** | Make the behavior understood and bounded enough for the team to size. | Which unknown prevents a responsible estimate? |
| **S — Small** | Fit a short delivery interval while retaining end-to-end value. | Can it be split further without producing a horizontal layer? |
| **T — Testable** | Define evidence that can confirm the behavior. | What actor-visible or external-system outcome proves it? |

INVEST is a review prompt, not proof that a story is good. A useful dependency may remain; make it explicit rather than pretending independence.

## Confirm with Example Mapping

For each story, capture:

- **Rules** already agreed for the behavior;
- **Examples** that make each rule concrete, including boundaries and exceptions;
- **Questions** whose answers are not yet known;
- **New stories** discovered while exploring the examples.

When the expected outcome is unknown, record a question rather than fabricating an example. Never invent unresolved product policies.

Write acceptance examples only for confirmed outcomes. For unresolved outcomes, list only the policy question; do not write Given/When/Then for an unknown expected outcome.

Use Given/When/Then only when it improves clarity:

- **Given** establishes relevant context, not incidental setup;
- **When** states one actor action or external event;
- **Then** states an observable result for a user or external system.

Avoid asserting internal database rows as the result. Phrase outcomes in the domain language and keep implementation details outside the example.

## Apply the Quality User Story Framework

The Quality User Story Framework (QUS) complements INVEST with intrinsic text and set checks. Apply its 13 criteria as diagnostics:

- **Syntactic:** well-formed, atomic, and minimal.
- **Semantic:** conceptually sound, problem-oriented, and unambiguous.
- **Semantic, set:** conflict-free.
- **Pragmatic, individual:** a full sentence and estimatable.
- **Pragmatic, set:** unique, uniform, independent, and complete.

QUS does not make a rigid sentence template mandatory. Use it to detect unclear cards and weak sets while preserving the 3Cs conversation.

## Split vertically

Slice vertically through observable end-to-end behavior.

- Prefer one narrower happy path across interaction, logic, and persistence over a complete frontend or backend layer.
- Split by workflow step, business rule, data variation, actor, happy path versus exception, operation, or capability level when each result remains valuable and observable.
- Keep one thin scenario working before adding breadth, automation, optimization, or rare exceptions.
- Do not split into `build UI`, `create API`, `add table`, or equivalent layers.
- Do not force technical work into user stories or invent fake personas. When a story or outcome is confirmed, track supporting infrastructure, refactoring, migrations, and spikes as engineering work linked to it.
- Require confirmed input evidence for the actor, that actor's goal, and an observable outcome before writing any user story. If the input contains only solution labels, say no stories are ready and return unvalidated solution candidates, engineering inputs, and clarification questions.
- Do not infer a customer, administrator, capability, or value from a component name.
- Do not call `CRUD`, `admin dashboard`, or similar solution labels enabling work while the product goal, allowed operations, or observable outcome is missing.
- After those facts are confirmed, derive the capability story from them; link a supporting solution label as enabling work only when it supports that confirmed user value.

## Review the story set

After reviewing each card, inspect the set:

| Check | Look for | Action |
| --- | --- | --- |
| Journey gaps | missing trigger, handoff, recovery, or observable completion | add a story or explicit out-of-scope note |
| Duplicates | different wording for the same actor, behavior, and value | merge or sharpen the distinction |
| Conflicts | incompatible rules, outcomes, or actor permissions | expose the decision; do not choose silently |
| Dependencies | hidden order, shared prerequisite, or end that assumes another means | remove, split, or record the dependency |
| Completeness | later actions without a creation path, or a release that cannot achieve its outcome | restore the thinnest coherent path |

## Complete generic reservation example

### Frame

**Prompt facts:** A customer can view available appointment times and request one. No policy has been supplied for duplicate requests, a slot closing during submission, or network failure.

**Product outcome candidate — unconfirmed:** Define a coherent outcome across `view available appointment times`, `request one`, and the as-yet-undefined result. This is a framing prompt, not evidence of the customer's job or value.

**Named actor and behavior:** The prompt names a customer and the behaviors `view available appointment times` and `request one`. No confirmed job or value, triggering circumstances, emotional progress, social progress, or observable submission outcome is supplied.

### Story map and releases

| Path status | First named behavior | Next named behavior | Observable result | Later |
| --- | --- | --- | --- | --- |
| Prompt terms | view available appointment times | request one | not supplied | not supplied |
| Neutral skeleton | `view available appointment times` | `request one` — semantics need confirmation | `[observable outcome needed]` | `[not supplied]` |

Only `view available appointment times` and `request one` are confirmed wording. They do not yet form a releasable path because the prompt supplies neither the exact semantics of `request one` nor an observable completion state.

**No release slice ready:** Keep the neutral skeleton at map level until the semantics and observable output are supplied. Calling it candidate, provisional, or unapproved would not authorize selecting an action or result.

### Behavior inventory — no user stories ready

- **B-1 — Confirmed behavior:** View available appointment times.
- **B-2 — Confirmed behavior:** `request one`.

These are behavior inventory items, not user-story cards. The prompt does not
supply the actor's goal or value, and it does not supply the observable outcome
of `request one`. Ask what progress or value the customer seeks and what result
they should observe. No user story or completion example is ready until those
answers are confirmed.

### Conversation and confirmation

**Confirmed wording:** The two named behaviors are `view available appointment times` and `request one`.

No acceptance example is ready for either named behavior. The prompt does not
state which available-time output should be visible, what `request one` means,
or which result follows. List those decision questions without inventing
example data, matching behavior, submission, approval, or status outcomes.

**Exceptions and unresolved questions:**

- Viewing output: What observable output confirms `view available appointment times`?
- Request semantics: What action does `request one` perform, and what observable result follows?
- Duplicate policy: What counts as a duplicate use of `request one`, and what observable result should follow?
- Closed-slot policy: What should happen if the named time is no longer available during `request one`?
- Network policy: What should the customer observe after a network failure during `request one`?

These are questions or candidate decisions, not acceptance facts. Confirm them before adding corresponding rules and observable examples.

## Sources and independence

- [Jobs to Be Done Theory — Christensen Institute](https://www.christenseninstitute.org/theory/jobs-to-be-done/)
- [The New User Story Backlog Is a Map — Jeff Patton](https://jpattonassociates.com/the-new-backlog/)
- [User stories and the 3Cs — Ron Jeffries attribution](https://www.mountaingoatsoftware.com/agile/user-stories)
- [INVEST in Good Stories, and SMART Tasks — Bill Wake](https://xp123.com/invest-in-good-stories-and-smart-tasks/)
- [Introducing Example Mapping — Cucumber](https://cucumber.io/blog/bdd/example-mapping-introduction/)
- [Gherkin Reference — Cucumber](https://cucumber.io/docs/gherkin/reference/)
- [Improving agile requirements: the Quality User Story framework and tool — Lucassen et al.](https://link.springer.com/article/10.1007/s00766-016-0250-x)

This skill is an independent synthesis. This project is not affiliated with, endorsed by, or certified by the authors or organizations linked above.

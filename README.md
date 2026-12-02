# Write User Stories

[한국어](README.ko.md)

Write User Stories turns rough product ideas into user journeys, thin release
slices, testable user stories, and explicit unknowns. It preserves what is known,
labels assumptions and candidate decisions, and does not invent user research or
product policy.

## Who it is for

The skill is for product managers, founders, designers, engineers, and delivery
teams who need to:

- turn a product or web-app idea into a journey and a bounded backlog;
- replace a flat feature bundle with a thin vertical release candidate;
- split oversized or technical-layer stories without losing user value;
- add observable acceptance examples while keeping unresolved policy visible; or
- review a story or story set with 3Cs, INVEST, Story Mapping, Example Mapping,
  Gherkin, and QUS.

## What it produces

Depending on the request, the skill produces:

1. a product outcome and evidence-aware actor jobs;
2. a chronological story map;
3. thin release candidates and explicit MVP boundaries;
4. concise user-story cards;
5. observable acceptance examples; and
6. confirmed facts, assumptions, candidate decisions, and unresolved questions.

The workflow is `Frame → Map → Slice → Write → Confirm → Review`. See the
[full conventions](skills/write-user-stories/references/convention.md) for the
quality and evidence rules.

## Before and after

- [Before: a vague appointment web-app request](examples/before.md)
- [After: bounded analysis, behavior inventory, and unresolved questions](examples/after.md)

The example deliberately leaves duplicate, closed-slot, network-recovery,
confirmation-status, payment, and cancellation policies unresolved.

## Install

```sh
git clone https://github.com/robfold/user-stories.git
mkdir -p ~/.agents/skills/
cp -R user-stories/skills/write-user-stories ~/.agents/skills/
```

## Use

Invoke the skill in Codex or another compatible agent:

```text
$write-user-stories Turn this product idea into a journey, a thin MVP slice,
testable user stories, acceptance examples, and explicit unknowns: ...
```

## Testing

```sh
python3 -m unittest discover -s tests
```

## Optional next step: Painless Spec

When the story map and release slice are understood and you need a fuller
functional specification, [Painless Spec](https://github.com/robfold/painless-spec)
is a complementary optional next step. It is not a dependency of Write User
Stories, and this skill can be installed and used on its own.

## Sources and independence

This skill directly draws on:

- [Jobs to Be Done Theory — Christensen Institute](https://www.christenseninstitute.org/theory/jobs-to-be-done/)
- [User stories and the 3Cs — Ron Jeffries attribution](https://www.mountaingoatsoftware.com/agile/user-stories)
- [INVEST in Good Stories, and SMART Tasks — Bill Wake](https://xp123.com/invest-in-good-stories-and-smart-tasks/)
- [User Stories and User Story Examples — Mike Cohn](https://www.mountaingoatsoftware.com/agile/user-stories)
- [The New User Story Backlog Is a Map — Jeff Patton](https://jpattonassociates.com/the-new-backlog/)
- [Example Mapping — Cucumber](https://cucumber.io/docs/bdd/example-mapping/)
- [Gherkin Reference — Cucumber](https://cucumber.io/docs/gherkin/reference/)
- [Improving agile requirements: the Quality User Story framework and tool — Lucassen et al.](https://link.springer.com/article/10.1007/s00766-016-0250-x)

This project is independent and is not affiliated with, endorsed by, or certified by
these authors or organizations.

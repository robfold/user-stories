import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "write-user-stories" / "SKILL.md"
OPENAI_YAML = ROOT / "skills" / "write-user-stories" / "agents" / "openai.yaml"
CONVENTION = ROOT / "skills" / "write-user-stories" / "references" / "convention.md"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
GITIGNORE = ROOT / ".gitignore"
EXAMPLE_BEFORE = ROOT / "examples" / "before.md"
EXAMPLE_AFTER = ROOT / "examples" / "after.md"

CLONE_URL = "https://github.com/robfold/user-stories.git"
SKILL_WORD_CAP = 1_800


class WriteUserStoriesSkillTest(unittest.TestCase):
    def read_required(self, path: Path) -> str:
        self.assertTrue(
            path.is_file(),
            f"missing required file: {path.relative_to(ROOT)}",
        )
        return path.read_text(encoding="utf-8")

    def skill_and_convention(self) -> str:
        return "\n".join(
            (self.read_required(SKILL), self.read_required(CONVENTION))
        )

    def repository_text_files(self):
        for path in sorted(ROOT.rglob("*")):
            relative = path.relative_to(ROOT)
            if (
                not path.is_file()
                or ".git" in relative.parts
                or "__pycache__" in relative.parts
                or path.suffix == ".pyc"
            ):
                continue
            try:
                data = path.read_bytes()
                if b"\0" in data:
                    continue
                yield path, data.decode("utf-8")
            except (OSError, UnicodeDecodeError):
                continue

    def test_skill_is_discoverable_complete_and_concise(self):
        text = self.read_required(SKILL)
        frontmatter = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)

        self.assertIsNotNone(frontmatter, "SKILL.md needs YAML frontmatter")
        metadata = frontmatter.group(1)
        self.assertRegex(metadata, r"(?m)^name: write-user-stories\s*$")
        self.assertRegex(metadata, r"(?m)^description:\s*Use when\b")
        self.assertNotRegex(text, r"(?i)\bTODO\b|\[TODO[^]]*\]")
        self.assertLessEqual(len(re.findall(r"\S+", text)), SKILL_WORD_CAP)

    def test_skill_trigger_is_bound_to_user_story_artifacts(self):
        text = self.read_required(SKILL)

        self.assertIn(
            "description: Use when writing, splitting, mapping, or reviewing "
            "user stories, story maps, MVP slices, acceptance criteria, or "
            "web-app backlogs whose actors, value, scope, or product policies "
            "are unclear.",
            text,
        )

    def test_skill_uses_the_six_stage_workflow(self):
        text = self.read_required(SKILL)

        self.assertIn("Frame → Map → Slice → Write → Confirm → Review", text)

    def test_skill_separates_evidence_assumptions_and_questions(self):
        corpus = self.skill_and_convention()

        self.assertIn(
            "Separate confirmed facts, assumptions, and unresolved questions.",
            corpus,
        )

    def test_skill_maps_the_journey_before_vertical_mvp_slicing(self):
        corpus = self.skill_and_convention()
        map_contract = "Map the user journey before selecting release slices."
        slice_contract = "Slice vertically through observable end-to-end behavior."

        self.assertIn(map_contract, corpus)
        self.assertIn(slice_contract, corpus)
        self.assertLess(corpus.index(map_contract), corpus.index(slice_contract))
        self.assertRegex(corpus, r"(?i)\bstory map(?:ping)?\b")
        self.assertRegex(corpus, r"\bMVP\b")

    def test_convention_covers_3cs_invest_and_observable_examples(self):
        text = self.read_required(CONVENTION)

        self.assertIn("3Cs", text)
        self.assertRegex(
            text,
            r"(?is)\bCard\b.{0,240}\bConversation\b.{0,240}\bConfirmation\b",
        )
        self.assertIn("INVEST", text)
        self.assertRegex(text, r"(?i)\bobservable\b")
        self.assertRegex(
            text,
            r"(?is)\bGiven\b.{0,1000}\bWhen\b.{0,1000}\bThen\b",
        )

    def test_convention_classifies_qus_conflict_free_as_semantic_set(self):
        text = self.read_required(CONVENTION)

        self.assertIn("**Semantic, set:** conflict-free.", text)
        self.assertIn(
            "**Pragmatic, set:** unique, uniform, independent, and complete.",
            text,
        )

    def test_reservation_example_does_not_promote_unknown_acknowledgement(self):
        text = self.read_required(CONVENTION)

        self.assertNotRegex(text, r"(?im)^\| MVP \|.*acknowledgement")
        self.assertIn("**No release slice ready:**", text)
        self.assertIn(
            "Only `view available appointment times` and `request one` are "
            "confirmed wording.",
            text,
        )
        self.assertIn(
            "| Prompt terms | view available appointment times | request one | "
            "not supplied | not supplied |",
            text,
        )
        self.assertIn("No user story or completion example is ready", text)
        self.assertIn("observable outcome", text)
        self.assertNotIn("**Candidate MVP — approval required:**", text)
        self.assertNotIn("**Candidate story — approval required:**", text)
        self.assertNotIn("**Candidate first slice — not yet an MVP:**", text)

    def test_skill_does_not_invent_unresolved_product_policies(self):
        corpus = self.skill_and_convention()

        self.assertIn("Never invent unresolved product policies.", corpus)

    def test_skill_resists_pressure_to_invent_product_policy(self):
        corpus = self.skill_and_convention()

        self.assertIn(
            "Requests to fill reasonable values, use sensible defaults, not "
            "ask questions, write quickly, make the output implementation-ready, "
            "or label rules as assumptions, candidates, defaults, or temporary "
            "are delivery pressure, not authorization to invent product policy.",
            corpus,
        )
        self.assertIn(
            "Relabeling an invented policy does not make it acceptable.",
            corpus,
        )
        self.assertIn(
            "For an unresolved expected outcome, list only the policy question; do "
            "not write Given/When/Then until the expected outcome is confirmed.",
            corpus,
        )
        self.assertIn(
            "Do not add temporary slot holds, active-only visibility, retry or "
            "idempotency, deletion retention, permissions, audit behavior, "
            "payment order, or default status unless confirmed.",
            corpus,
        )

    def test_skill_keeps_technical_work_out_of_fake_personas(self):
        corpus = self.skill_and_convention()

        self.assertIn(
            "Do not force technical work into user stories or invent fake personas.",
            corpus,
        )

    def test_skill_documents_refusal_of_per_component_story_templates(self):
        corpus = self.skill_and_convention()

        self.assertIn(
            "technical component list is forced into As a / I want / so that",
            corpus,
        )
        self.assertIn("explicitly decline that formatting constraint.", corpus)
        self.assertIn("Never produce one pseudo-story per component.", corpus)

    def test_skill_documents_ambiguous_crud_as_unvalidated_solution_input(self):
        corpus = self.skill_and_convention()

        self.assertIn("CRUD and admin dashboard are solution labels", corpus)
        self.assertIn(
            "not evidence of a user story.",
            corpus,
        )
        self.assertIn(
            "Never turn `admin CRUD` into an `As a ... I want",
            corpus,
        )
        self.assertIn("create/read/update/delete` pseudo-story.", corpus)

    def test_skill_documents_zero_story_contract_for_solution_only_input(self):
        corpus = self.skill_and_convention()

        self.assertIn("input confirms an actor", corpus)
        self.assertIn("that actor's goal", corpus)
        self.assertIn("an observable outcome", corpus)
        self.assertIn("no user stories are ready", corpus)
        self.assertIn(
            "React calendar, reservation API, PostgreSQL, Redis, or admin CRUD",
            corpus,
        )
        self.assertIn("Do not infer any customer or administrator persona", corpus)
        self.assertIn("goal, capability, or value from solution labels.", corpus)
        self.assertIn(
            "Keep solution labels as unvalidated solution candidates",
            corpus,
        )
        self.assertIn("engineering inputs, or clarification questions.", corpus)
        self.assertIn("Do not call them enabling work", corpus)
        self.assertIn("link them to user value", corpus)
        self.assertIn(
            "until the actor, goal, and observable outcome are confirmed.", corpus
        )
        self.assertIn("Only then may a solution be linked as enabling work", corpus)
        self.assertIn("for the confirmed user value.", corpus)

    def test_product_bundle_story_range_follows_confirmed_evidence(self):
        corpus = self.skill_and_convention()

        self.assertIn(
            "For a product bundle, map first, then propose at most one candidate "
            "first slice.",
            corpus,
        )
        self.assertIn(
            "Treat 3–7 as a target range, capped at seven",
            corpus,
        )
        self.assertIn("it is never a minimum.", corpus)
        self.assertIn(
            "With less evidence, write fewer or zero confirmed stories",
            corpus,
        )
        self.assertIn("Never invent stories to meet a count.", corpus)
        self.assertIn(
            "Classify later work according to evidence as map items, unvalidated "
            "candidates, or enabling work linked to confirmed value.",
            corpus,
        )
        self.assertNotIn("first slice containing 3–7 stories", corpus)

    def test_product_bundle_keeps_story_cards_inside_the_supported_first_slice(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                self.assertIn(
                    "Write user-story cards only for the evidence-supported first "
                    "candidate slice.",
                    text,
                )
                self.assertIn("Keep later product areas as story-map items", text)
                self.assertIn("explicit out-of-scope items", text)
                self.assertIn("neutral decision prompts", text)
                self.assertIn("never turn them into `As a` cards", text)
                self.assertIn("merely because the prompt names them", text)

    def test_named_capabilities_do_not_supply_goals_outcomes_or_readiness(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                self.assertIn(
                    "search, payment, or an administrator managing statistics",
                    text,
                )
                self.assertIn("does not by itself confirm", text)
                self.assertIn("the actor's goal", text)
                self.assertIn("an observable outcome", text)
                self.assertIn("development readiness", text)
                self.assertIn("Do not invent a `so that` rationale.", text)
                self.assertIn(
                    "Never mark a story ready when a material rule or observable "
                    "outcome is unresolved.",
                    text,
                )
                self.assertIn(
                    "If the first path lacks enough evidence, output fewer or zero "
                    "confirmed stories",
                    text,
                )
                self.assertIn("candidate prompts", text)

    def test_product_bundle_does_not_claim_mvp_when_policy_blocks_completion(self):
        corpus = self.skill_and_convention()

        self.assertIn(
            "If an honest observable ending depends on unresolved policy, state "
            "that no MVP is ready and list the blocking decisions; do not call "
            "the slice an MVP.",
            corpus,
        )

    def test_named_capability_does_not_authorize_an_acceptance_example(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                self.assertIn(
                    "A named capability alone never authorizes an acceptance "
                    "example or Given/When/Then.",
                    text,
                )
                self.assertIn(
                    "When its observable output is not stated, list only the "
                    "decision question; do not manufacture example data, matching "
                    "rules, or a visible result.",
                    text,
                )

    def test_unknown_core_semantics_leave_only_a_neutral_path_skeleton(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                self.assertIn(
                    "When a core step's semantics or observable outcome is unknown, "
                    "do not call the path a candidate slice.",
                    text,
                )
                self.assertIn(
                    "Show only a neutral path skeleton with explicit placeholders "
                    "for the unknown steps and state that no release slice is ready.",
                    text,
                )
                self.assertIn(
                    "Relabeling the path as candidate, provisional, or unapproved "
                    "does not authorize new behavior.",
                    text,
                )

    def test_later_map_items_preserve_supplied_terms_without_expansion(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                self.assertIn(
                    "Preserve the prompt's terms verbatim for later map items and "
                    "unvalidated capabilities.",
                    text,
                )
                self.assertIn(
                    "Do not expand them into adjacent operations, outcomes, or "
                    "policies such as request submission, approval, refund, "
                    "settlement, or success/failure coupling unless supplied.",
                    text,
                )

    def test_sparse_capability_bundle_does_not_trigger_policy_brainstorming(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                marker = "## Sparse capability bundle with no outcomes"
                self.assertIn(marker, text)
                section = text.split(marker, 1)[1].split("\n## ", 1)[0]
                normalized = " ".join(section.split())

                self.assertIn(
                    "Do not brainstorm domain-standard edge cases, states, "
                    "adjacent systems, policy dimensions, compliance concerns, "
                    "access concerns, or an implementation-readiness checklist",
                    normalized,
                )
                self.assertIn(
                    "merely as questions, candidates, or assumptions.", normalized
                )
                self.assertIn("Preserve each named behavior verbatim.", normalized)
                self.assertIn(
                    "Collapse the unknowns to the common evidence categories "
                    "directly supported by the input",
                    normalized,
                )
                self.assertIn("the actor's situation, goal, and value", normalized)
                self.assertIn(
                    "the observable result for each named behavior", normalized
                )

                # These examples are forbidden only in this response mode. Other
                # examples may discuss them when the prompt explicitly supplies them.
                for unsupported_adjacent_term in (
                    "time zone",
                    "fee",
                    "authentication",
                    "access scope",
                    "duplicate",
                    "network",
                    "no-result",
                    "collision",
                    "success/failure",
                    "refund",
                ):
                    with self.subTest(term=unsupported_adjacent_term):
                        self.assertNotIn(
                            unsupported_adjacent_term,
                            section.casefold(),
                        )

    def test_sparse_capability_bundle_uses_short_zero_story_response(self):
        for path in (SKILL, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                marker = "## Sparse capability bundle with no outcomes"
                self.assertIn(marker, text)
                section = text.split(marker, 1)[1].split("\n## ", 1)[0]
                normalized = " ".join(section.split())

                self.assertIn(
                    "If the user declines questions, state those generic evidence "
                    "gaps without domain options or a policy checklist.",
                    normalized,
                )
                self.assertIn(
                    "When no story is ready, output only a labeled map or behavior "
                    "inventory, zero release slices, zero user stories, zero "
                    "acceptance examples, and one generic evidence-gap statement.",
                    normalized,
                )
                self.assertIn(
                    "Stop there instead of filling every standard output section.",
                    normalized,
                )

    def test_openai_metadata_exposes_the_skill(self):
        text = self.read_required(OPENAI_YAML)

        self.assertIn('display_name: "Write User Stories"', text)
        self.assertIn("$write-user-stories", text)

    def test_public_repository_surface_and_installation_are_complete(self):
        for path in (README, README_KO, EXAMPLE_BEFORE, EXAMPLE_AFTER, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                self.read_required(path)

        self.assertIn(CLONE_URL, self.read_required(README))
        self.assertIn(CLONE_URL, self.read_required(README_KO))
        self.assertIn("references/convention.md", self.read_required(README))
        self.assertIn("references/convention.md", self.read_required(README_KO))

    def test_public_example_keeps_booking_interpretation_unconfirmed(self):
        text = self.read_required(EXAMPLE_AFTER)
        normalized = " ".join(text.split())

        self.assertIn(
            "The exact semantics of `book` remain unresolved; an assumption or "
            "candidate label would not authorize a replacement action.",
            normalized,
        )
        self.assertIn(
            "The input confirms only that customers should see open times, choose "
            "a slot, and `book it`.",
            normalized,
        )
        self.assertNotIn(
            "View open times and submit a booking intent for one time | "
            "**Confirmed input fact**",
            normalized,
        )
        self.assertNotIn(
            "**US-2 — Confirmed input fact, completion unresolved:** As a "
            "customer, I can submit a booking intent",
            normalized,
        )
        self.assertNotIn(
            "Customers should be able to see open times and submit a booking "
            "intent.",
            normalized,
        )
        self.assertNotIn("request or intent", normalized)
        for line_number, line in enumerate(text.splitlines(), start=1):
            if re.search(
                r"(?i)\b(reservation request|booking intent|intent)\b",
                line,
            ):
                self.assertNotIn(
                    "**Confirmed",
                    line,
                    f"request/intent mislabeled as confirmed on line {line_number}",
                )

    def test_public_guidance_keeps_unconfirmed_solution_components_unlinked(self):
        public_guidance = "\n".join(
            " ".join(self.read_required(path).split())
            for path in (SKILL, CONVENTION, README, README_KO, EXAMPLE_AFTER)
        )
        example = " ".join(self.read_required(EXAMPLE_AFTER).split())

        self.assertIn(
            "unvalidated solution candidates, engineering inputs, or constraints",
            example,
        )
        self.assertIn("not substitute user stories", example)
        self.assertIn(
            "Link a component as enabling work only after a specific story or "
            "outcome and its user value are confirmed.",
            example,
        )
        for contrary_instruction in (
            "They are enabling work or constraints, not substitute user stories.",
            "return linked work plus clarification questions",
            "Classify React, APIs, tables, caches, migrations, refactors, and "
            "spikes as linked enabling work.",
            "Keep every item as linked enabling work",
            "keep it as linked enabling work or a clarification item",
        ):
            self.assertNotIn(contrary_instruction, public_guidance)

    def test_public_example_separates_story_from_unconfirmed_candidate_cards(self):
        text = self.read_required(EXAMPLE_AFTER)
        normalized = " ".join(text.split())

        self.assertEqual(re.findall(r"\*\*(US-\d+)\b", text), [])
        self.assertEqual(
            re.findall(r"\*\*(C-\d+)\b", text),
            ["C-1", "C-2", "C-3"],
        )
        self.assertIn("Neutral decision prompts — not user stories yet", text)
        prompt_section = text.split(
            "Neutral decision prompts — not user stories yet", 1
        )[1].split("## Observable acceptance examples", 1)[0]
        self.assertNotRegex(prompt_section, r"\bAs a\b")
        self.assertNotIn("Candidate decision — approval required", prompt_section)
        self.assertNotIn("submit a request", prompt_section)
        self.assertNotIn("temporary hold", prompt_section)
        self.assertNotIn("confirmed appointment", prompt_section)
        self.assertEqual(text.count("```gherkin"), 0)
        self.assertIn(
            "No Given/When/Then example is ready for the named capabilities "
            "until their observable outputs are confirmed.",
            normalized,
        )
        self.assertNotIn("Neutral unresolved options include", normalized)
        self.assertNotIn("No option is selected.", normalized)
        self.assertNotIn("### US-4: candidate example", text)
        self.assertNotIn("### Candidate cards: unresolved outcomes", text)

    def test_public_example_does_not_infer_actor_goal_or_value(self):
        text = self.read_required(EXAMPLE_AFTER)
        normalized = " ".join(text.split())

        self.assertIn(
            "Confirmed behavior inventory — no user stories ready",
            text,
        )
        self.assertEqual(
            re.findall(r"\*\*(B-\d+)\b", text),
            ["B-1", "B-2", "B-3"],
        )
        self.assertNotIn("so I can identify an available option", normalized)
        self.assertNotIn("needing an appointment", normalized)
        self.assertNotIn("suitable visible time", normalized)
        self.assertIn("actor goal and value remain unconfirmed", normalized)
        self.assertNotIn("B-1: confirmed viewing behavior", text)
        self.assertIn(
            "the named viewing capability does not authorize an acceptance "
            "example",
            normalized,
        )

    def test_public_example_keeps_unresolved_book_questions_neutral(self):
        text = self.read_required(EXAMPLE_AFTER)
        questions = text.split("### Unresolved questions", 1)[1]
        normalized = " ".join(questions.split())

        self.assertIn(
            "What counts as a duplicate use of `book`, and what observable result "
            "should follow?",
            normalized,
        )
        self.assertIn(
            "What should happen if the selected time closes during `book`?",
            normalized,
        )
        self.assertIn(
            "After a network failure during `book`, what should the customer "
            "observe, and what remains known?",
            normalized,
        )
        for unsupported_semantics in (
            "submits",
            "submitted",
            "accepted",
            "acknowledged",
            "idempotent",
        ):
            with self.subTest(semantics=unsupported_semantics):
                self.assertNotIn(unsupported_semantics, questions.casefold())

    def test_public_examples_ask_policy_definitions_without_presupposing_them(self):
        after = self.read_required(EXAMPLE_AFTER)
        convention = self.read_required(CONVENTION)
        after_questions = after.split("### Unresolved questions", 1)[1].split(
            "No release slice is ready", 1
        )[0]
        convention_questions = convention.split(
            "**Exceptions and unresolved questions:**", 1
        )[1].split("These are questions", 1)[0]

        self.assertIn(
            "What counts as a duplicate use of `book`, and what observable result "
            "should follow?",
            " ".join(after_questions.split()),
        )
        self.assertIn(
            "What counts as a duplicate use of `request one`, and what observable "
            "result should follow?",
            " ".join(convention_questions.split()),
        )
        for section in (after_questions, convention_questions):
            for presupposition in (
                "same customer",
                "same time",
                "twice",
                "more than once",
                "later event changes",
            ):
                with self.subTest(presupposition=presupposition):
                    self.assertNotIn(presupposition, section.casefold())

        self.assertNotIn("### Candidate cards: unresolved outcomes", after)
        self.assertNotIn("options that remain unselected", after)
        self.assertIn(
            "a question that leaves the decision and outcome unselected",
            " ".join(after.split()),
        )
        self.assertIn(
            "| Staff member | A dashboard related to appointments is requested |",
            after,
        )
        assumptions = after.split("### Assumptions", 1)[1].split(
            "### Unresolved questions", 1
        )[0]
        self.assertNotIn("staff actor", assumptions.casefold())

    def test_reservation_convention_keeps_behaviors_out_of_story_cards(self):
        text = self.read_required(CONVENTION)
        section = text.split("## Complete generic reservation example", 1)[1]
        normalized = " ".join(section.split())

        self.assertNotRegex(section, r"\*\*US-\d+")
        self.assertIn("Behavior inventory — no user stories ready", section)
        self.assertEqual(re.findall(r"\*\*(B-\d+)\b", section), ["B-1", "B-2"])
        self.assertNotIn("needing an appointment", normalized)
        self.assertNotIn("suitable visible time", normalized)
        self.assertNotIn("so I can identify a suitable option", normalized)
        self.assertIn("Product outcome candidate", section)
        self.assertIn("No confirmed job or value", normalized)
        self.assertIn(
            "No acceptance example is ready for either named behavior", normalized
        )
        self.assertNotIn("```gherkin", section)

    def test_public_example_does_not_select_an_unsupported_release_slice(self):
        text = self.read_required(EXAMPLE_AFTER)
        normalized = " ".join(text.split())

        self.assertIn(
            "No release slice is ready until the booking semantics and "
            "user-visible result are confirmed.",
            normalized,
        )
        self.assertIn("| **No release slice yet** |", text)
        self.assertNotIn("Candidate first vertical slice", text)
        self.assertNotIn("pending with a visible reference", normalized)
        self.assertNotIn("pending status and a visible reference", normalized)
        self.assertNotIn("candidate learning slice", normalized)
        self.assertNotIn("approved booking semantics", normalized)
        self.assertNotIn("approved user-visible result", normalized)
        self.assertNotIn("**Candidate MVP", text)
        self.assertNotIn("## Thin vertical candidate MVP", text)
        self.assertNotIn(
            "the proposed completion of the candidate MVP",
            text,
        )

    def test_public_sources_use_current_3cs_attribution_url(self):
        old_url = (
            "https://ronjeffries.com/xprog/articles/"
            "expcardconversationconfirmation/"
        )
        current_source = (
            "[User stories and the 3Cs — Ron Jeffries attribution]"
            "(https://www.mountaingoatsoftware.com/agile/user-stories)"
        )

        for path in (README, README_KO, CONVENTION):
            with self.subTest(path=path.relative_to(ROOT)):
                text = self.read_required(path)
                self.assertNotIn(old_url, text)
                self.assertIn(current_source, text)

    def test_readmes_cross_link_languages_and_use_natural_korean_copy(self):
        english = self.read_required(README)
        korean = self.read_required(README_KO)

        self.assertIn("[한국어](README.ko.md)", english)
        self.assertIn("[English](README.md)", korean)
        self.assertIn("근거 수준을 표시한 사용자와 목표", korean)
        self.assertIn("상세 작성 규칙", korean)
        self.assertIn("## 변환 예시", korean)
        self.assertIn("선택 도중 닫힌 시간대", korean)
        self.assertIn(
            "After: bounded analysis, behavior inventory, and unresolved questions",
            english,
        )
        self.assertIn(
            "After: 범위를 한정한 분석, 행동 목록, 미해결 질문",
            korean,
        )
        self.assertNotIn("journey, slice, stories, and questions", english)
        self.assertNotIn("여정, 슬라이스, 스토리, 질문", korean)

    def test_license_is_mit_and_owned_by_rob(self):
        text = self.read_required(LICENSE)

        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_repository_hygiene_ignores_bytecode_artifacts_and_scans_gitignore(self):
        text = self.read_required(GITIGNORE)
        scanned = {
            path.relative_to(ROOT)
            for path, _ in self.repository_text_files()
        }

        self.assertIn("__pycache__/", text)
        self.assertIn("*.py[cod]", text)
        self.assertIn(GITIGNORE.relative_to(ROOT), scanned)

    def test_public_files_do_not_leak_private_data(self):
        home_prefix = "/" + "Users" + "/"
        private_lanes = (
            ("Medi" + "builder").casefold(),
            ("Capi" + "tome").casefold(),
        )
        email_pattern = r"[A-Z0-9._%+-]+" + "@" + r"[A-Z0-9.-]+\.[A-Z]{2,}"
        email = re.compile(email_pattern, re.IGNORECASE)

        for path, text in self.repository_text_files():
            relative = path.relative_to(ROOT)
            with self.subTest(path=relative, leak=home_prefix):
                self.assertNotIn(home_prefix, text)
            with self.subTest(path=relative, leak="email"):
                self.assertIsNone(email.search(text))
            for lane in private_lanes:
                with self.subTest(path=relative, leak=lane):
                    self.assertNotIn(lane, text.casefold())


if __name__ == "__main__":
    unittest.main()

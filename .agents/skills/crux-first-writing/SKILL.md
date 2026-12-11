---
name: crux-first-writing
description: "Write or revise prose that says what something is: a definition, a glossary or ontology entry, a README front page, a documentation section, a decision record body, a code comment. Start from the object's essence, state it positively, and derive the text from it. Apply on every revision too, including a one-sentence fix after review feedback. Use crux-first-reasoning first when what is true or central is still open; use direct-prose (or an installed external style/docs skill such as technical-documentation, technical-writing, or technical-language) afterwards for form and wording. Skip chat replies, status reports, translations, and change records such as changelogs, release notes and migration guides."
---

# Crux-First Writing

**Goal:** A text about an object tells the reader what the object is now, so the reader can use it correctly. Every sentence follows from the object's essence, in the same way that `crux-first-reasoning` organizes an answer around the dominant tension.

## Method

1. **Find the essence before writing.** Place the object in the whole it belongs to. Ask what it connects or contains, what role it plays there, and what gives it its own nature among its neighbours. In terms of contradiction, the essence is the principal aspect of the contradiction that governs the object. For example, a link carries the relation between the objects at its two ends, plus its own sentence about these two instances. The essence is found when it fits in one positive sentence; until then, settle it with `crux-first-reasoning`, the code, or the person.
2. **Open with the essence, then unfold it hierarchically.** Derive the text's structure from the essence in order of importance—core nature first, then the parts, behaviour, guarantees, and use that follow from it—rather than enumerating attributes, files, or implementation details as a flat list. Every detail and figure in the body must directly clarify the object's governing essence, boundary, or cost; move unrelated background and raw implementation tallies (file counts, LOC, commit hashes, test counts) to a linked reference or bottom index. A sentence that does not follow from the essence shows one of two things. Either the essence is incomplete, so return to step 1, or the sentence belongs to another object or an on-demand reference, so move it there.
3. **Test each sentence: does it state a property the object has now?** A sentence that passes stays, and takes the positive form where one exists ("merged after checks pass"). A real guarantee stays even when only a negative form fits. A sentence about a rejected alternative, an earlier version, or what other things do goes to the record that holds history, such as a decision record or changelog, or is deleted. The test reads what a sentence means, so it also catches farewells written in the present tense ("is not stored", "no document keeps a list").
4. **Revise from the essence.** Feedback on one sentence usually exposes a wrong or missing view of the whole. Restate the essence, reread the whole passage it governs, and rewrite what the old view produced. A text patched sentence by sentence becomes a diff of its past versions.

## Working with other Skills

- `crux-first-reasoning` and `independent-judgment` decide what is true and what is central. This Skill writes from their settled result.
- **Boundary with `core/soul.md` and `crux-first-reasoning`:** this Skill governs durable prose that states what something is (definitions, READMEs, doc sections, ADR bodies, code comments); everyday chat replies, pilot reviews, and status syntheses stay under `core/soul.md` and `crux-first-reasoning`. All three share the same anti-flat-listing standard: lead with essence and hierarchy instead of flat enumeration.
- `direct-prose` (maintained: sharp English or Chinese essays, critiques, methodology writeups, and public posts) shapes stance-clear wording without replacing the essence or order set here. Optional external style/docs skills—`technical-documentation` (developer docs), `technical-writing` (calm internal Chinese engineering docs/reviews), `technical-language` (controlled voice-stripped English copy), and `writing-for-agents` (agent-facing instructions)—can be handed off to when installed locally; when not installed, keep the essence and order set here and apply the target register's plain-language conventions directly (when applying contractions for developer docs, apply them to the negations that remain after step 3).
- A host repository's own prose standard governs where it is stricter or more specific.

## Boundaries

- Change records narrate change by purpose; step 3 sends history to them, and their own writing follows their purpose.
- Match depth to the text. A one-line comment needs one true sentence.

For evaluation cases, see `references/evaluation.md`.

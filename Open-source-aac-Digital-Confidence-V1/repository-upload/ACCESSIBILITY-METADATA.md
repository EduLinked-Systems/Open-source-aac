# Accessibility metadata upgrade plan
Scope: every registered Easy Read, AAC and visual learning asset; non-communication reference sheets are classified separately. Co-branding for the new collection is EduLinked × EduPsyched; retain verified rights statements and existing stable IDs.

## Profile (additive, no ID changes)
| Field | Type / controlled values | Evidence |
|---|---|---|
| primary_concept, plain_language_label | strings, en-AU | source label reconciled to artwork |
| alt_text | concise literal description | visual inspection, not a claim about comprehension |
| communication_function | array: request, refuse, consent, ask, inform, choose, describe, express feeling, navigate learning, other, unknown | reviewer confirms intended use |
| symbol_type | single-concept pictogram, contextual illustration, realistic visual support, reference sheet, unknown | visual QA |
| representation | people, objects, gesture, abstract symbol, device, mixed | inspection |
| complexity | low, medium, high, unknown | calibrated reviewer rating; count focal concepts and competing elements |
| visual_observations | observable focal object, text presence, background, transparency, direction, perspective | inspect PNG; do not infer clinical benefit |
| legibility_tests | array of size_px, background, outcome, method, reviewer, date | 64px and 128px; on white and dark backgrounds; fail/review/pass |
| semantic_review | pending, pass, fail, needs-review, with evidence | match asset to intended communication concept including direction and ambiguous context |
| cognitive_accessibility | pending, tested-with-notes, needs-revision | documented participant observations; no diagnostic assumptions |
| learner_validation | status, method, evidence ref, scope, date | voluntary accessible review by AAC/Easy Read users; no personal identifiers in public data |
| language_and_culture | language, locale, context, cultural interpretation notes | expert/user review; no blanket universality claims |
| use_constraints | plain language, required accompanying label, non-substitution warnings | reviewer; distinguish instructional imagery from direct AAC |
| accessibility_review | review status, reviewer role, date, evidence link, version | review receipt |
| accessible_alternatives | related asset IDs, modality, relation | only verified equivalent or alternative |
| accessibility_summary | readable summary of limitations and tested use | derive from evidence above |
| accessibility_approval | pending, approved-for-specified-use, rejected, superseded | accountable human authority and exact scope |

## Rollout
1. Baseline: preserve current thumbnails, labels, alt text, source filenames, rights status and existing evidence. Classify source names of conflicting duplicates as provenance, not synonyms.
2. Mechanical checks: dimensions, alpha, actual visible bounds, decode integrity, metadata completeness and links. Record method and result. Review small icon size; no automated PASS for meaning.
3. Visual QA in batches: assess literal clarity, one dominant idea, orientation, realistic gestures, distinguishability, contrast on intended background, text dependence, visual clutter and representation. Prioritise ambiguous labels, consent, refusal, privacy, scams, and other high-consequence concepts. Compare related variants without silently declaring equivalence.
4. AAC semantics: explicit vocabulary/function and plain-language synonyms. Identify false friends, symbol ambiguity and whether the asset is a direct communication symbol or a teaching illustration. Keep distinct concepts and versions.
5. User validation: use the existing accessible curriculum review process, engage AAC/Easy Read users and record scoped outcomes (meaning recognition, choice accuracy, feedback). No claim of clinical certification or universal understanding. Unknowns stay pending.
6. Publication controls: separate rights clearance from access review; approve only a specific version and intended use. Provide retrieval filters for review status/approval, communication function, symbol type, concept, and size-test result. Update the embedded metadata and master-derived hashes on approval.
7. Regression: validate manifest/schema, no orphaned assets, no duplicated IDs; ensure catalogue covers all current collections. Test samples by exact ID and plain-language meaning. Record source tree and local checks. Update existing catalogue in the same commit; no mandatory Actions or new infrastructure.

## Current baseline
New collection: 139 unique source images including two reference sheets; 150 source filename mappings. Alt text describes visible content and thumbnail review is recorded. Four duplicate-label conflicts and other ambiguity flags require semantic review; no formal learner validation or contrast/size-test claims inferred. Existing asset records retain their original status; absent fields are unknown, not passes. Existing binary metadata has not been rewritten by this upload. Do not use reference sheets as individual symbols.

# Open-source AAC — Realistic Easy Read V1

A machine-readable, accessibility-first **candidate release** of ten realistic photographic-style visual resources associated with **Amplify Youth — Video Voices Lab**.

The files and data are ready for GitHub upload, **but public reuse permission is not yet established**. Public visibility is not equivalent to an open licence. Do not claim CC0, CC BY, or another licence until the rights holder has confirmed a valid licence and any restrictions. The repository is currently public: uploading these assets there makes them publicly accessible, even before licensing is settled.

## Contents

- `assets/realistic-easy-read/v1/`: 10 original WebP images, with stable IDs retained.
- `data/assets.json`: machine-readable image registry, including checksums, dimensions, accessibility text, conceptual purpose, provenance and rights status.
- `data/assets.csv`: accessible spreadsheet-compatible registry export.
- `data/asset.schema.json`: machine-readable JSON Schema for individual records.
- `scripts/validate_assets.py`: standard-library-only validator for identifiers, filenames, checksums, required alt text and rights metadata.
- `docs/RELEASE-CHECKLIST.md`: publication and rights review gates.
- `docs/ACCESSIBILITY.md`: accessible integration patterns and limitations.

## Quick start

```bash
python3 scripts/validate_assets.py
```

Embed an image using its stored path, and take its `alt_text` from `data/assets.json`. Adapt alt text to the specific learning context; descriptions are not automatically equivalent to true AAC symbols.

## Identity and reuse

Stable identifiers are not recycled. A changed depiction should receive a new version and preserve its previous provenance. The collection contains realistic visual learning supports; **it is not yet a validated AAC vocabulary** or an authorised symbol system. No claim is made that a specific individual depicted is a real participant.

## Licensing and attribution

Every record currently uses `NOASSERTION` for `licence` and `pending-rights-verification` for `licence_status`. This is deliberate. A proposed open-source/open-content designation is not a legal grant of permission. See `docs/RELEASE-CHECKLIST.md`.

## Repository setup

On the repository's empty default `main` branch, upload the contents of **this directory** (not the containing ZIP) via **Add file → Upload files**. An initial commit will create the branch. No GitHub Actions workflow is included, avoiding workflow minutes and unnecessary automation. After rights and release checks, issue an appropriate licence and release tag.

# Release checklist — Realistic Easy Read V1

- [ ] Confirm creator, copyright owner and authority to sublicense each original image (including any AI service terms, third-party reference material or commissioned work).
- [ ] Confirm informed consent and applicable publicity/privacy rights for any recognisable real people **if the images were derived from actual persons**; do not infer identities from generated imagery.
- [ ] Decide an appropriate licence for the artwork (e.g. CC BY 4.0 for images where rights are established) and an explicit licence for metadata/code if desired. **Do not label assets as open source yet without this decision.**
- [ ] Record verified creator, rights holder, licence, source and approval for each asset in `data/assets.json` and regenerate `data/assets.csv` from the JSON.
- [ ] Human-review each depiction for realistic perspective, accurate devices, meaningful semantic action, diversity, age-respectful presentation and safeguarding.
- [ ] Confirm alt text and the intended lesson/use of each illustration with actual users/co-designers; do not treat the images as individual AAC symbols without comprehension testing.
- [ ] Confirm authorised programme attribution and publishing identity before public release.
- [ ] Run `python3 scripts/validate_assets.py` and inspect all 10 original files visually.
- [ ] Reconcile any pre-existing asset IDs or publishing records before distributing or renaming the files.
- [ ] Record human release approval and date; then publish a versioned release rather than silently replacing files.

**Public repository warning:** GitHub's public repository view exposes uploaded artwork immediately, regardless of missing licence. For prerelease work containing uncleared rights, keep assets in a local ZIP or use a private repository/branch with appropriate controls.

# Open-source AAC — canonical discovery
Discover EduLinked and EduPsyched Easy Read, AAC and visual learning resources across collections. Individual records retain their own co-branding, source, approval and rights status.

- [Agent instructions](AGENTS.md)
- [Machine-readable catalogue](catalog.json)
- [CSV catalogue](catalog.csv)
- [Linked data](catalog.jsonld)
- [Metadata schema](asset.schema.json)
- [Accessibility metadata plan](ACCESSIBILITY-METADATA.md)

Search: `python scripts/search.py "ask for help" --include-staged`. After upload and rebuild, omit --include-staged. Inspect the returned metadata including rights, semantic review, accessibility review and release status before use. Use --include-review to inspect ambiguous candidates and --approved-only for strict approved/verified filtering; absence of results is not an error. The current catalogue resolves live repository paths; verify binary availability before publishing. Reference QA sheets are not individual AAC assets.

Copy the files in this patch directly into the existing repository root (do not nest inside a new folder). The root README, AGENTS, llms.txt and catalog files are the canonical discovery entry points. The existing Digital Confidence upload sits inside a nested directory; the new root catalogue resolves its actual paths without moving those files. Then run `python scripts/rebuild_catalog.py` from a complete checkout, and `python scripts/validate.py`. Commit the updated catalogue with the new files. Existing collections stay in place. Existing nested copies of discovery files are superseded by these root files; do not use the old nested catalogue. A public catalogue is discoverable through available tools; no assurance of automatic search engine or AI platform indexing.

## Public web discovery
See [SEO.md](SEO.md) for the canonical publication gate and [publication.csv](publication.csv) for the approval/media mapping. Use [scripts/build_gallery.py](scripts/build_gallery.py) to generate HTML and the image sitemap after authorisation. Existing Oncord Easy Read site is the target, no new site created.

# Open-source AAC — canonical discovery
Discover EduLinked and EduPsyched Easy Read, AAC and visual learning resources across collections. Individual records retain their own co-branding, source, approval and rights status.

- [Agent instructions](AGENTS.md)
- [Machine-readable catalogue](catalog.json)
- [CSV catalogue](catalog.csv)
- [Linked data](catalog.jsonld)
- [Metadata schema](asset.schema.json)
- [Accessibility metadata plan](ACCESSIBILITY-METADATA.md)

Search: `python scripts/search.py "ask for help" --include-staged`. After upload and rebuild, omit --include-staged. Inspect the returned metadata including rights, semantic review, accessibility review and release status before use. Use --include-review to inspect ambiguous candidates and --approved-only for strict approved/verified filtering; absence of results is not an error. URLs for staged assets do not work until uploaded. Reference QA sheets are not individual AAC assets.

Upload the contents of repository-upload/ into the existing repository root (do not nest this directory). Then run `python scripts/rebuild_catalog.py` from a complete checkout, and `python scripts/validate.py`. Commit the updated catalogue with the new files. Existing collections stay in place. Do not upload the separate source-documents folder. A public catalogue is discoverable through available tools; no assurance of automatic search engine or AI platform indexing.

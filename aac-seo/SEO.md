# Public image discovery standard
Canonical source: repository-root catalog.json, stable IDs and source hashes. Public search discovery is an additional publication gate, not a substitute for accessibility or rights review.

For each public asset, record in publication.csv the exact asset ID/hash, approved decision, evidence reference, licence URL, attribution, verified public media URL and media_verified=yes. Review only on the existing site; publication approval is not automatically inferred from GitHub visibility. Candidate/unknown artwork and reference sheets are excluded from production. Do not mark approval on behalf of a reviewer.

Public landing pages must have unique descriptive titles, literal alt text, HTML img elements, visible topical descriptions, credit and licence, stable links, accessible native markup, canonical URL, ImageObject structured data and image sitemap entry. Use a public media URL on the verified EduLinked domain rather than assuming ownership of GitHub's raw domain. Reuse existing verified media URLs where available; otherwise publish only approved web copies to the existing Oncord media library. The repo remains the master.

Run scripts/build_gallery.py --review --out review (local/private only; noindex is not an access control).
After approvals and same-domain media checks: python scripts/build_gallery.py --base-url https://www.edulinked.com.au/easy/images/ --out public
The path is proposed; confirm actual Oncord route and import/hosting conventions first. If Oncord routes differ, adjust base and deployed paths together. Verify each live landing page and image is accessible to Googlebot, returns HTTP 200, has no noindex or robots exclusion, and is linked from the existing /easy/ page. Submit the generated image sitemap at its actual live URL through the verified Search Console property; use URL Inspection for representative pages. Monitor indexing rather than promise Google Images placement.

No automation dispatch or additional infrastructure. Rebuild when the underlying asset catalogue or approval changes. Source docs:
https://developers.google.com/search/docs/appearance/google-images
https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps
https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl

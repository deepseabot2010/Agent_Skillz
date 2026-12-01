# Open Graph, Twitter/X cards, share images, alt text

Open Graph protocol: https://ogp.me/ (core properties `og:title`, `og:type`, `og:image`, `og:url`; commonly also `og:description`, `og:site_name`). Social platforms read these when a link is shared; they do not rank a page in search. Card behavior is platform-defined and changes; test with each platform's own preview/debug tool before claiming a result.

## Tag set to check
```html
<meta property="og:title" content="PLACEHOLDER title">
<meta property="og:description" content="PLACEHOLDER summary">
<meta property="og:type" content="website">
<meta property="og:url" content="https://example.com/page">
<meta property="og:image" content="https://example.com/images/share.jpg">
<meta property="og:image:alt" content="PLACEHOLDER description of image">
<meta name="twitter:card" content="summary_large_image">
```
(Twitter/X falls back to Open Graph for most fields; `twitter:card` is the one that selects the card layout. Recheck platform docs.)

## Share-image guidance
- Absolute HTTPS URL, publicly fetchable without login or cookies, stable (not a signed expiring URL).
- Approximately 1.91:1 landscape (for example 1200x630) works broadly; keep important content centered; avoid tiny text. Verify the current recommendation per platform.
- File size moderate (a few hundred KB to low MB); JPEG/PNG are the safest formats.
- No PII, private order data, or customer faces without permission; no misleading imagery.
- One distinct image per important page where practical; a generic brand card is an acceptable fallback.

## Alt text
- Describe what the image contributes in context, in a short plain sentence; include a relevant keyword only if natural.
- Informational charts: state the takeaway; linked images: state the destination/action; decorative: `alt=""`.
- Do not start with "image of"; do not repeat adjacent caption verbatim; do not stuff.
- Key information should also be in text, not only in images.
- Image SEO: descriptive filenames, responsive sizes, supported formats, images included in indexable pages.

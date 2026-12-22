# AI Reciprocity Terms (ART)

## Why not MITNC?

It is not about punishing users or forcing them to join an idealism, it is about balancing the scales in the age of AI.

This is an annex/complement to your license, not a standalone license. It was audited by Opus 5.6, Fable 5.3, Gemini Neon, Gemini Carbon, Sol, Astra, Grok and Gemma 4 abliterated on December 21, 2026, on the summer solstice, during the longest night of the year.

## Annexes

- AGPL-3.0: [ART-1.0-AGPL-3.0.md](annexes/ART-1.0-AGPL-3.0.md)
- GPL-3.0: [ART-1.0-GPL-3.0.md](annexes/ART-1.0-GPL-3.0.md)
- MIT, BSD (2-Clause and 3-Clause), ISC: [ART-1.0-MIT.md](annexes/ART-1.0-MIT.md)

## Adopt it

1. Copy the annex for your license into the root of your repository, unchanged, as `AI-RECIPROCITY.md`.
2. Add this line to the license section of your README:

```markdown
AI reciprocity (training, research, and study): see [AI-RECIPROCITY.md](AI-RECIPROCITY.md).
```

3. **MIT, BSD, or ISC only** (creates a custom, source-available license, not OSI Open Source): in `LICENSE`, append the `Subject to...` notice to your copyright line and add the supplement line right below it:

```text
Copyright (c) <year> <owner>. Subject to the AI Reciprocity Terms 1.0 (LicenseRef-ART-1.0) in AI-RECIPROCITY.md.
These terms supplement the license below and make it a custom, source-available license.
```

Use `<base> AND LicenseRef-ART-1.0` (for example `MIT AND LicenseRef-ART-1.0`) in package metadata, and include `AI-RECIPROCITY.md` in published packages. Get the agreement of anyone else who holds copyright in the project, and do not offer another license next to it: with `MIT OR Apache-2.0`, anyone could pick the other one. AGPL-3.0 projects can include your code; GPL-only projects cannot.

For AGPL-3.0 and GPL-3.0, leave `LICENSE` and your SPDX identifier unchanged.

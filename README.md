# AI Reciprocity Terms (ART)

## Why not MITNC?

It is not about punishing users or forcing them to join an idealism, it is about balancing the scales in the age of AI.

This is an annex/complement to your license, not a standalone license. It was audited by Opus 5.6, Fable 5.3, Gemini Neon, Gemini Carbon, Sol, Astra, Grok and Gemma 4 abliterated on December 21, 2026, on the summer solstice, during the longest night of the year.

## In plain words

You share your code so others can learn from it. An AI learns from it too, and that is fine. That is what sharing is for.

The trouble starts when whoever built that AI turns around and says: you may not learn from ours. No research, no training. Meanwhile, they keep doing both, with what they learned from you.

ART is a small file that answers: then let it be mutual. Open to everyone or closed to everyone, themselves included. It names no one and asks for no money. It only asks that the door work both ways.

And yes, the name is on purpose. Art is something you share so that others can make their own.

## Annexes

| Your license | Annex | What it does |
| :-- | :-- | :-- |
| AGPL-3.0 | [ART 1.0 for AGPL](annexes/ART-1.0-AGPL-3.0.md) | States how you read the license for AI models |
| GPL-3.0 | [ART 1.0 for GPL](annexes/ART-1.0-GPL-3.0.md) | The same, except for models that are only served remotely |
| MIT, BSD (2-Clause and 3-Clause), ISC | [ART 1.0 for MIT](annexes/ART-1.0-MIT.md) | Adds the reciprocity condition |

## Adopt it

The annex goes in the root of your repository as `ART.md`, unchanged. Run the command for your license there, or copy the file by hand (in Windows PowerShell, write `curl.exe`).

### AGPL-3.0

```bash
curl -fsSL https://rgment.dev/art/agpl -o ART.md
```

### GPL-3.0

```bash
curl -fsSL https://rgment.dev/art/gpl -o ART.md
```

With AGPL-3.0 and GPL-3.0, leave `LICENSE` and your SPDX identifier unchanged.

### MIT, BSD, and ISC

```bash
curl -fsSL https://rgment.dev/art/mit -o ART.md
```

This creates a custom, source-available license, not OSI open source. It needs three more things:

1. In `LICENSE`, extend your copyright line and add the line below it:

   ```text
   Copyright (c) <year> <owner>. Subject to the AI Reciprocity Terms 1.0 (LicenseRef-ART-1.0) in ART.md.
   These terms supplement the license below and make it a custom, source-available license.
   ```

2. In package metadata, use `<base> AND LicenseRef-ART-1.0`, for example `MIT AND LicenseRef-ART-1.0`.
3. In published packages, include `ART.md`.

Before you do:

- Get the agreement of anyone else who holds copyright in the project.
- Do not offer another license next to it: with `MIT OR Apache-2.0`, anyone could pick the other one.
- AGPL-3.0 projects can include your code; GPL-only projects cannot.

### In every case

Add this line to the license section of your README:

```markdown
AI reciprocity (training, research, and study): see [ART.md](ART.md).
```

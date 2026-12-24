# AI Reciprocity Terms (ART)

**We are not trying to stop artificial intelligence from learning from us. We are trying to stop those who learn from us from forbidding us to learn from them.**

On the longest night of the year, the December solstice, this annex was born. It is not a standalone license, it only complements yours. And since it is about AI, it seemed only fair to have several AIs audit it.

> **TL;DR:** when a project carries ART:
>
> - **You use the project:** nothing changes. Use any tool you like, AI included.
> - **You train an AI on it:** go ahead. Just do not forbid others to learn from yours.
> - **It is an AGPL or GPL project:** the rule you already know applies. What you build from it and share stays open, and an AI is no exception.

## In plain words

You share your code so others can learn from it. An AI learns from it too, and that is fine. That is what sharing is for.

The trouble starts when whoever built that AI turns around and says: you may not learn from ours. No research, no training. Meanwhile, they keep doing both, with what they learned from you.

ART is a small file that answers: then let it be mutual. Open to everyone or closed to everyone, themselves included. It names no one and asks for no money. It only asks that the door work both ways.

> **Free software has done this before.** The AGPL exists because running software as a service opened a gap the GPL did not cover. I think AI opened another one. Maybe ART is not the final answer, but I think the question is worth asking.

And yes, the name is on purpose: every artist studies those who came before.

## Why not MITNC?

MITNC keeps the MIT license but shuts out one company and its tools, and whoever works with those tools pays for it too.

ART asks the provider to change its conduct, not the user to change tools. It is not about punishing users or forcing them to join an idealism, it is about balancing the scales in the age of AI.

## Annexes

| Your license | Annex | What it does |
| :-- | :-- | :-- |
| MIT, BSD (2-Clause and 3-Clause), ISC | [ART 1.0 for MIT](annexes/ART-1.0-MIT.md) | Adds the reciprocity condition |
| AGPL-3.0 | [ART 1.0 for AGPL](annexes/ART-1.0-AGPL-3.0.md) | States how you read the license for AI models |
| GPL-3.0 | [ART 1.0 for GPL](annexes/ART-1.0-GPL-3.0.md) | The same, except for models that are only served remotely |

## Adopt it

### 1. Download `ART.md` into the root of your repository

Run the command for your license (in Windows PowerShell 5.1, write `curl.exe`), or copy the file by hand, and keep it unchanged:

#### MIT, BSD (2-Clause or 3-Clause), and ISC

```bash
curl -fsSL https://raw.githubusercontent.com/rgment-dev/ai-reciprocity-terms/main/annexes/ART-1.0-MIT.md -o ART.md
```

#### AGPL-3.0

```bash
curl -fsSL https://raw.githubusercontent.com/rgment-dev/ai-reciprocity-terms/main/annexes/ART-1.0-AGPL-3.0.md -o ART.md
```

#### GPL-3.0

```bash
curl -fsSL https://raw.githubusercontent.com/rgment-dev/ai-reciprocity-terms/main/annexes/ART-1.0-GPL-3.0.md -o ART.md
```

### 2. Link it in the license section of your `README.md`

```markdown
AI reciprocity (training, research, and study): see [ART.md](ART.md).
```

In an AGPL or GPL fork, `ART.md` speaks only for the parts of those who adopted it. To adopt it for your own work too, say so next to that link.

**Using AGPL-3.0 or GPL-3.0? You are done.** Leave `LICENSE` and your SPDX identifier unchanged. GitHub will keep recognizing your license.

### 3. Extra step for MIT, BSD, and ISC

On their own, MIT, BSD, and ISC allow almost any use, so `LICENSE` itself has to say that `ART.md` applies.

Before you start:

- Get the agreement of any other copyright holders whose work ART will cover. Third-party files keep their own license.
- Do not dual-license: with `MIT OR Apache-2.0`, an operator can simply pick Apache-2.0.
- AGPL-3.0 projects can include your code. Projects under the GPL alone cannot.

Then:

1. In `LICENSE`, extend your copyright line and add the notice right below it:

   ```text
   Copyright (c) <year> <owner>. Subject to AI Reciprocity Terms 1.0 in ART.md.
   These terms (LicenseRef-ART-1.0) supplement the license below and make it a
   custom, source-available license.
   ```

   > GitHub will show **View license** instead of the name of your license. That is intentional: the reciprocity condition makes it a custom, source-available license, not OSI open source.

   In a fork, keep `ART.md` and the existing notices. To adopt it for your own work too, add your own copyright line with the same notice.

2. If your project has package metadata (npm, crates.io, PyPI), set its license field to `<base> AND LicenseRef-ART-1.0`, for example `MIT AND LicenseRef-ART-1.0`, and include `ART.md` in the packages you publish. npm shows a warning for `LicenseRef`; that is expected. If you use per-file SPDX headers, update yours the same way. Earlier releases keep the license they were published under.

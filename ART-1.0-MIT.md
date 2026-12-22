# AI Reciprocity Terms 1.0 for MIT-style licenses

Identifier: `LicenseRef-ART-1.0-MIT`

This Work is licensed under the base license specified in LICENSE, which
is the MIT, BSD 2-Clause, BSD 3-Clause, or ISC license, supplemented by
the following additional terms. Where a conflict exists
between these additional terms and the base license, these additional
terms govern the use of this Work by AI Systems and their Operators.

Note: adding these terms creates a custom, source-available license. It
is not an OSI-approved Open Source license.

## 1. Definitions

- **"Work"** means the copyrightable software, source code,
  documentation, schemas, datasets, metadata, and generated outputs
  included in this repository.
- **"AI System"** means any artificial intelligence, machine learning,
  large language model, or automated reasoning system, including its
  weights, training pipelines, evaluation harnesses, and hosted APIs.
- **"Operator"** means any legal entity or organization that develops,
  trains, fine-tunes, distills, hosts, or commercially provides an AI
  System.
- **"Individual Contributor"** means a human developer, researcher, or
  user interacting with the Work through an AI System solely as a local
  or personal coding, reading, debugging, or documentation assistant.

## 2. Prohibition on Asymmetric AI Training and Evaluation

An Operator is prohibited from using this Work, directly or indirectly,
for training, fine-tuning, distillation, automated dataset aggregation,
or internal model evaluation or benchmarking, UNLESS **both** of the
following conditions are continuously met:

a) **Reciprocity (open weights and code).** The resulting model weights,
   the modifications to this Work, and the minimal documentation
   required to reproduce the model's use of this Work are made publicly
   available under terms at least as permissive and reciprocal as this
   license.

b) **Symmetry of use (no research asymmetry).** The Operator does not
   impose, through its terms of service, licensing agreements, account
   policies, or technical controls, any restriction specifically aimed
   at prohibiting or obstructing third parties, independent researchers,
   or developers from conducting AI research, safety auditing,
   benchmarking, or competitive evaluation using its AI System.
   Standard, content-neutral safeguards (such as rate limits, anti-abuse
   measures, or prohibitions against illegal activity) do not violate
   this condition.

## 3. Safe Harbor for Individual Contributors

Nothing in Section 2 restricts an Individual Contributor from using any
AI System (including proprietary or closed-weight assistants) to read,
understand, debug, refactor, document, or author contributions to this
Work, provided that:

- the interaction is initiated by a human for individual assistance or
  for preparing a contribution to this repository; and
- any contribution submitted to this repository is licensed back under
  these same terms.

This Safe Harbor protects the human contributor from license
termination. It does not grant the AI System's Operator a license to
retain, train on, or evaluate using this Work unless Section 2 is
satisfied.

## 4. Termination

Any Operator that violates Section 2 automatically loses all rights
granted under this license with respect to the Work. Rights are restored
only upon full and verifiable compliance with Section 2.

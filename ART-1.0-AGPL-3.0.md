# AI Reciprocity Terms 1.0 for the GNU AGPL version 3

Short name: ART-1.0-AGPL-3.0

These terms accompany a Program licensed under version 3 of the GNU
Affero General Public License (the "License"), as specified in LICENSE.
They are not part of the License and were not written, reviewed, or
endorsed by its publisher.

They contain four things:

- a statement of how the Adopting Holders read the License for AI models
  (Sections 2 and 3), which adds no condition;
- two additional permissions under section 7 of the License (Sections 4
  and 5), which are optional and may be removed from a copy as section 7
  allows;
- the notice and origin terms that sections 7(b) and 7(c) of the License
  allow (Section 6); and
- a reservation the law provides for (Section 7).

They add no further restriction within the meaning of section 10 of the
License. If any part were held to be one, that part alone has no effect.
Apart from the permissions in Sections 4 and 5, nothing here limits or
waives any right under the License.

## 1. Definitions

- **"Program"**, **"modify"**, **"based on"**, **"covered work"**,
  **"convey"**, and **"Corresponding Source"** have the meanings the
  License gives them.
- **"Adopting Holders"** means the copyright holders who adopted these
  terms, each for the parts of the Program in which they hold copyright.
- **"Model"** means the weights or other learned parameters of a machine
  learning system, in any form, including fine-tuned, merged, quantized,
  and adapter weights.
- **"Training"** means training, fine-tuning, distilling, adapter
  training, or any other process that produces or changes a Model.
- **"Covered Model"** means a Model that is based on the Program, as
  Section 2 reads that term.

## 2. How the Adopting Holders read the License for AI models

This section states how the Adopting Holders read conditions the License
already contains. It applies only where an act requires copyright
permission, and it adds no condition.

a) **Training can modify the Program.** Training a Model on the Program
   in a fashion requiring copyright permission is to "modify" it under
   section 0 of the License. The resulting Model is a work "based on"
   the Program, in particular where its weights retain, or it can
   reproduce, protectable expression from the Program.

b) **Models made from a Covered Model.** A Model produced from a Covered
   Model by fine-tuning, merging, quantization, adapter training, or
   any other technique that copies or adapts its weights is likewise
   based on the Program. Changing the format, precision, or packaging
   of the weights does not change this.

c) **Conveying.** Whoever conveys a Covered Model, including by offering
   its weights for download, must license it as a whole under section 5
   of the License and provide its Corresponding Source under section 6.

d) **Network use.** Whoever makes a Covered Model, or has another make
   it exclusively on its behalf, and lets users interact with it
   remotely, directly or through an API, a chat interface, or another
   service, must have it prominently offer those users its Corresponding
   Source, as section 13 of the License requires. Keeping the weights on
   a server does not remove that duty.

e) **Corresponding Source of a Model.** The preferred form for modifying
   a Model is what its developer uses to modify it: the weights in the
   form used for further Training, together with the Training,
   data-processing, and inference code, the scripts, and the
   configuration. None of these alone is the complete source. Section 1
   of the License alone decides how far training data is included; this
   section neither extends nor waives it.

f) **Copies inside datasets and indexes.** A dataset, corpus, retrieval
   index, or other store that contains copies of all or part of the
   Program contains the Program. Conveying it conveys those copies under
   the License. Separate works in the same collection keep their own
   licenses, as the last paragraph of section 5 of the License provides,
   as long as the terms of the collection do not limit its users' rights
   in the Program.

g) **Output and retrieval.** As section 2 of the License provides, the
   output of a Model is covered only if the output, given its content,
   constitutes a covered work. Output that reproduces or adapts a
   protectable part of the Program is such a work, and giving it to a
   user conveys it. The same holds where a retrieval service gives its
   users passages of the Program in a way that requires copyright
   permission.

h) **What stays out of reach.** Section 2 of the License permits making,
   running, and propagating covered works that are not conveyed, without
   conditions. Running or evaluating the Program, and a Model neither
   conveyed nor offered to remote users, carry none of these duties.
   Synthetic data and output that do not reproduce the Program, and
   embeddings that hold no copy of it, are not covered works. Using an
   AI system as a tool to read, search, debug, or change the Program is
   not Training.

## 3. Research is free, and stays free downstream

a) **Free for everyone.** The License lets anyone run and study the
   Program for any purpose. Researching, evaluating, benchmarking, and
   auditing the Program or a Covered Model, and publishing what is
   found, need no further permission.

b) **No one may fence in a Covered Model.** Each recipient of a Covered
   Model receives it under the License, and section 10 of the License
   forbids imposing further restrictions on the rights it grants. The
   Adopting Holders read that as covering terms of service, license
   agreements, and technical measures that forbid recipients from
   running a Covered Model to research, evaluate, benchmark, or audit
   it. This reading reaches that Covered Model only, and protects those
   who receive its weights or its source. It does not by itself reach
   the terms of a hosted service that conveys no copy. Section 3 of the
   License also applies to technical measures placed on a Covered Model.

## 4. Additional permission: open and researchable models

As an additional permission under section 7 of the License, you may
convey a Covered Model, or let users interact with it remotely, without
licensing the Model as a whole under the License, and without providing
training material other than the Program to whatever extent the License
would require it, provided that, while you do so:

a) you offer everyone who receives or uses the Model, at no charge, its
   complete weights and the Training code, scripts, and configuration
   used to produce it, under terms that let them use, study, modify, and
   share them;

b) you state which Program, and which version of it, the Model is based
   on; and

c) your terms, policies, and technical measures do not prohibit or
   obstruct third parties from researching, safety auditing,
   benchmarking, or comparatively evaluating the AI systems you provide.
   Rate limits, security measures, and bans on unlawful conduct that
   apply regardless of those purposes are not obstruction.

The Program itself, and every copy of it, stays under the License. This
permission is optional. If you do not meet its conditions you simply do
not have it, and every right the License grants remains yours on the
License's own terms.

## 5. Additional permission: AI assistance

As an additional permission under section 7 of the License, anyone, a
person or an organization, may provide copies of the Program to an AI
system, local or hosted, interactive or automated, to get help reading,
searching, debugging, refactoring, documenting, or reviewing it, or
preparing contributions to it, without meeting sections 4 to 6 of the
License for that provision of copies.

Whatever is otherwise conveyed, including code made with that help,
remains subject to the License. This permission covers no Training and
gives the operator of the AI system no permission beyond the License.

## 6. Notices and origin

a) Under section 7(b) of the License, this legal notice must be
   preserved in the Program's material and in the Appropriate Legal
   Notices displayed by works containing it:

   > Additional terms under section 7 of the GNU AGPL version 3 apply:
   > AI Reciprocity Terms 1.0. See ART-1.0-AGPL-3.0.md.

b) Under section 7(c) of the License, no one may misrepresent the origin
   of material taken from the Program, and modified versions of it,
   including a Covered Model, must be marked in reasonable ways as
   different from the original. A model card is a suitable place.

The same line, placed in the relevant source files, is the notice that
section 7 of the License asks for when terms are added.

## 7. Reservation for text and data mining

For Article 4(3) of Directive (EU) 2019/790 and equivalent laws, the
Adopting Holders expressly reserve reproduction and extraction of the
Program for text and data mining, including Training. This sets aside
only the statutory exception. It withdraws no permission the License
grants, and mining under the License remains allowed on its terms.

## 8. Termination

Section 8 of the License applies unchanged. The Adopting Holders regard
providing the Corresponding Source, or ceasing to convey and serve the
Covered Model, as ceasing the violation.

## 9. What these terms do not do

They do not reach Training that stays private, which the License
permits without conditions. They do not make the License depend on how
anyone runs its own services: Section 4 is an offer, not a condition.
And they matter only where the reading in Section 2 holds. Whoever
believes that Training needs no copyright permission will rely on
neither the License nor these terms.

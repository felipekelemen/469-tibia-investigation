# Second round — 469 investigation

**Result: no verifiable translation; zero books with validated plaintext.** The experiments below were implemented and executed, with positive and negative controls. The results do not exclude complete cipher families.

## Hill modulo 29

The later matrix, singular in 26, is invertible in 29. We test 320 explicit conventions with both matrices, orientations, senses, five representations, bases and offsets. The alphabet was fixed as A–Z, space, point and interrogation. The external scorer preserves these characters; the choice occurs only in the 68 discovery books. The two books held-out contain only 61 codes and belong to a single correlated component, inherited limitation of the first round.

The best candidate had −7,002258 score in discovery and −7,015629 in reserve. 39 block controls, repeating the entire selection, gave **p=0,475**. English positive control received −3,671481 against −6,679836 shuffled. Artificial roundtrips with real keys recovered the text exactly, including explicit tail score and treatment. No candidate produced consistent English. [Details and conventions](hill29.md).

## Homophony with bigram control

We run search with identical budget on data and controls: two restarts, 5.000 mutations each, 19 shuffles and 19 Euler track controls preserving exactly length, code counts, bigrams and ends. The Euler sampler is not uniform on all possible tracks. In short held-out books, some controls cannot change the sequence.

The p in the held-out were **0,20** against shuffle and **0,45** against bigrams. The improvement in discovery did not become validated translation. Most importantly: an independent positive, English encrypted with two homophones per letter, recovered only **26/61 letters(42,6%)** without the key. With the real key, fixture is recovered fully. The search has no power to reject homophony: improving the recovery of positives becomes a condition before claiming exclusion. [Method and results](homophonic_controls.md).

## Residual channel and variations between stretches

In the 779 distinct symbolic contexts of length 8 shared between books, 56 use more than one stream of codes, up to four variants. Therefore, it is not appropriate to affirm that the choice of homophones is invariably fixed by context. At the same time, the average numerical agreement between occurrences of different books is 96,262%, far above 199 nulls that preserve the symbolic sequence and counts of each code per symbol/book. There is strong contextual dependence, compatible with reuse and other deterministic mechanisms; it does not identify a message.

The expansion and deduplication of divergences left 106 maximal snippets. The 181 differences told in these snippets include 51 digit reversals and 130 other homophones; they remain dependent, not 181 independent events. The 19/91 pair does not count as homophonic reversal because it has different labels in the imported table. An example has 105 symbols, of which 102 identical initial codes and three divergent endings.

The hypothesis of pair orientation as bits was tested in 16 conventions (offsets 0–7 and inversion), with 99 stratified nulls and maximum selection. **p=0,28**, without English reading. This search for ASCII in the complete corpus is exploratory, not semantic test in holdout. [Residual channel](residual_channel.md).

## Map geometry and skulls

We test 53 functions of the two digits: arithmetic/bitwise operations and functions of skull matrices such as lookup or bilinear shape of bit vectors. None allows you to reproduce exactly the 99 labels with a univalent result table. The best function derived from skulls still requires at least 59 incompatible codes. This rejects these specific models of a layer.

The near symmetry of the digits of the imported map is real: identification by unordered pair adjusts 98/99 entries, but has different 55 values and still fails in 19/91. It is not translation, nor compact explanation enough. The 999 controls and leave-one-code-out of the table are documented separately; they do not make the books or the previously learned table independent. [Geometry and limits](map_geometry.md).

## Validation, reproduction and next priority

The full suite contains **36 approved tests**. All seeds, literal outputs, scores and controls are versionable in results. Run:

```sh
python -m pip install -r requirements.txt
python scripts/bootstrap_sources.py
make round2
make test
```

The algorithmic priority is now a homophonic solver that first recovers prose in external positives with various seeds and number of homophones. Then freeze the budget and execute nulls with equivalent reotimization. For the residual channel, the next step is to model the variants of the long stretches and predict external occurrences instead of searching for short words. New fragments and pairs number/English attestations remain the best way to reduce ambiguity and get truly independent validation.

## Publication history: Overtaken lock

**Updating:** after reconnecting with access to all repositories, the push was successful. The scientific `b2936ab` commit reached the `main` branch, preserving the user's initial commit. The report below records previous attempts and no longer describes the current state.

The user-informed destination is https://github.com/felipekelemen/469-tibia-investigation . The remote initial commit was obtained and embedded locally without overwriting its history. After the user reconnects GitHub, git push, tree creation and writing by the endpoint Contents continued returning HTTP403, “Resource not accessible by integration”. None of these tests published file or updated main remote. The query of accessible installations returned empty list. The admin permissions displayed to the user do not demonstrate that the integration credentials can write. No manageable installation has been identified that we can fix by tool in this session, and we do not request chat secrets.

The bundle Git delivered contains the local history and the remote initial commit. As an alternative that uses GitHub authentication from your own machine:

```sh
git clone tibia-469-research.bundle 469-tibia-investigation
cd 469-tibia-investigation
git remote set-url origin https://github.com/felipekelemen/469-tibia-investigation.git
git push -u origin main
```

Push is normal, without force. If the remote has new commits, preserve them by patch/merge before publishing. Scientific history and results do not depend on this publication to be reproduced.

# Report — Tibia language 469

Execution date:10/11/2026. **No English translation algorithm has been validated.** This is a first round run, with corpus, sources, code, controls, negative results and tests. It is not a demonstration that a message is impossible. Verified translations: **0**.

## Results demonstrated and reach

| Question | Verifiable result | Limit |
|---|---|---|
| Community corpus |70 single books;11.263 digits; copies of the three identical repositories|Shared provenance; no game independent capture in this round|
| Intermediate layer |5.729 codes/symbols;195 zeros;99 codes→14 labels;roundtrip 70/70|Imported tokenization and map; nine ambiguous alignments; meaning not demonstrated|
| Leak |20 books contained in others; shares?12 digits connect all 70|Free split of these unfeasible shares at book level|
| Computer holdout |68 Discovery Books +2 held-out without snippets16 in common|Only 61 codes; the two held-out are correlated; smaller repetitions remain|
| earlier matrix |−7 determinant; invertible in 10,26,27,29,256|Condition required, no evidence of use|
| later matrix |−18 determinant; singular in 10,26,27,256; invertible in 29|rules out Hill reversible in the full domain of these modules, not other functions|
| Name Cribs |BEHOLDER/Old and BONELORD/posterior do not even generate cryptogram in the conventions tested|Historical relationships or extra layers remain open|
| Simple Generators |No LCG or recurrence in order 2 mod 100 satisfies the codes|Rejection only of the specified equations and representation|
| Honeminas |literal scalar product=83|Formula does not provide complete decoding procedure|

Full sources, settings and outputs are in [corpus](corpus.md), [matrices](matrix.md), [ciphers](ciphers.md) and [structure](structural.md).

## Cryptographic tests and controls

The matrix search examined 144 variants Hill mod 26 with explicit matrices, orientations, senses, groupings, bases and offsets. The trigram score slightly favored the corpus against digit shuffle (p=0,025), but this advantage did not support against global permutation of labels preserving all repetitions (p=0,275) or block shuffle 16(p=0,375).  Each control had 39 replicas and repeated the choice of maximum over the whole family. The output of the highest score is not consistent English. It is a screening in the complete corpus, without allegation of semantic holdout.

Another battery examined 1.092 related transformations, Vigenere with 469, keys 3478,BEHOLDER,BONELORD, columnar transposition and rail fence. A tetragram scorer trained in external English reference was frozen before selection. For each of three nulls were executed 19 replicas with the same complete search. The candidate selected in discovery had p=0,25 against uniform,0,40 against marginal shuffle and 0,15 against 8 blocks in holdout. You didn't produce coherent English. The score recognizes a positive English control, but this does not guarantee sensitivity to any gender or method.

A short homophonic search, four restarts of 5.000 mutations on map codes for letters, improved the score in discovery but fell into holdout and did not produce coherent reading.  There was no nullity with reotimization of this search; therefore, we did not attribute significance nor did we exclude homophonic substitution. General transpositions, arbitrary periods, complete permutation matrices, general diffusion algorithms and all the letter/syllable/word/concept segments were not exhausted in this round. The gaps are explicit.

## Previous claims submitted for audit

Arturo declares German solution; kimlage declares non-linguistic text. No verdict was taken as a premise. We have reproduced Arturo's public validator: 5/5 tests pass.  However, two consistency tests compare the same substring with the same map; both pass 100/100 random maps.  They're not semantic validation.  Frequency and CI do not identify language; an adjusted map compared to random maps not adjusted in the same data does not measure generalization capacity.

Apply v7 literally to kimlage reconstruction leaves 51 unmapped positions and does not literally reproduce seven of eight highlighted expressions. It is a transfer test, not reproduction of the CADST pipeline or refutation of every possible version of the method. Anagrams and repairs need independent deterministic rules to be evaluated as an algorithm. The broad allegation that there can be no message has also not been demonstrated by our finite tests.

## History and external clues

The search consulted 22 URLs, with access catalogues, hashes and HTTP faults. Tibia Wiki BR assigns Beholder→Bonelord to 8.61, patch from 23/08/2010; is a secondary source. later matrix is confirmed in the wiki, but no verifiable date of its change has been obtained. A later statement of simultaneity refers to a s2ward pass that does not provide that date: we do not promote it.

`3478` is the name/identifier of nostalgia creature in secondary source and occurs 24 times in books. Repetition is real, but does not constitute lexical translation. The averages of the controls change from 0,604(digits) to 19,102(blocks 16), showing how much the shared structure matters. Absences of short NPC codes also do not prove absolute separation of systems.

Avar Tar's poem and NPC's speeches are catalogued as distinct samples, without assuming common cipher. The English comment after the poem is not a parallel translation. An equivalence number→community word does not receive CipSoft-confirmed status. See [history and sources](history.md).

## Next Priority Experiments

1. **Extend external evidence:** get truly unpublished historical fragments and ideally, long pair cipher/plaintext attested. Reserve them before any adjustment. Compare corpus with independent capture of the game; the three current copies are not independent.
2. **Date skulls:** compare verifiable catches of customers/maps before and after 23/08/2010, recording source, version, coordinates and image; distinguish date of publication and date of scene. The nominal association should only guide keys after this test.
3. **Matrixes in other domains:** Test mod 29 with alphabet conventions and expansion fixed, and matrices such as permutation/index, against controls that preserve motifs. Do not choose conventions by looking at holdout.
4. **Homophony and segmentation:** optimization with equal budgets in data and controls, exact bigram and homophone nulls, syllables/words hypothesis with complexity penalty; distinct domain English scorers and attested text verification.
5. **Homophones and diffusion:** investigate residual information in the choice of codes, zero positions and chaining between modules with null copy models; predict external occurrences. Statistical gain without reading remains structural result.

The [hypothesis record](hypotheses.json) identifies the exact rejected model and its limitation, avoiding the repetition of already negative variants. The [protocol](validation_protocol.md) defines promotion conditions. No result of this round meets the main criteria of the project.

## Delivery and publication

Organized local repository, fixed sources, scripts, tests, and results executed. GitHub felipekelemen account has been recognized. Public creation has been attempted by GraphQL and REST and refused by integration permission (CreateRepository/HTTP403). There is no remote repository created or published proven. Publication depends on an empty, accessible or credential repository with the required permission set out of the chat.


Update: [second round executed](round2.md) tests the strongest mathematical priorities and controls; it also records the new remote destination and the writing lock checked after reconnection.

Publication update: After reconnection, the two rounds were published in https://github.com/felipekelemen/469-tibia-investigation, branch `main`, preserving the initial history. The above HTTP403 records are historical.

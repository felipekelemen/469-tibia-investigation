# Next experiments after Deep Research audit

> Historical record of the plan and its updates until round 23.
> The [mission plan v2](mission_plan_v2.md) is the current orientation after replanning.

Base: two scientific rounds published up to `1246af8`, full report received and [cross-checking of claims](research_crosswalk.md).  There is no new translation or official plaintext discovered in this review.  This plan replaces the provisional local draft.

## Decision

The report reinforces three paths: the ability of the solver, explanation of the modules and external evidence. We have corrected your recommendations on minimaps, Chayenne, independence from the sets and strength of historical evidence. The archaeology of skulls remains important, but it must not block all experiments or feed an unlimited search for arbitrary seeds.

Keep three competing representations: original digits; row 0 conditional; row 0 plus zeros homophones and metadata choices. The 99→14 step loses information about code choice; do not assume that this loss is irrelevant. Nor assume that intermediate labels are English.

## Lot A — preparing discrimination before seeking further readings

### P01. Inventory by source and validation feasibility

**Question:** What really new content and what attested equivalences do we have?

Expand the inventory of books, speeches, poems, interviews and surveys. For each sample: original source, date of occurrence and capture, version, bytes, hash, meaning explicitly provided and provenance of transcription. Separate source modality: Chayenne is developer response, but contains literal fragments of books; should not be forced to a codebook by word.

Execute exact matching, alignments and cover for raw reasons and applicable representations. Also compare with the already known upstream material and record historical exposure. Do not concatenate books to create false fragments that cross borders.

- Chayenne has already been examined: 11 and 9 occurrences of both parts. It serves as external attestation, not as independent holdout of books.
- Knightmare and Avar Tar do not appear fully and do not share 12-grams raw with the books in the current test. This does not prove transformed independence nor even distinct algorithm.
- Later samples in the calendar are not automatically new to the content or blind to this search.

Construct graph of dependencies of reasons, previously freezing criteria in digits and symbols. Measure whether it is possible to divide by components. If the components connect everything, emit **INVIABLE**, instead of relaxing the criterion after consulting scores. Smaller partitions may serve partial tests, but will not be called semantic independence.

**Delivery:** modal corpus versioned, attestation table and validation manifest. **Gate:** Any generalization claim identifies exactly which dependencies were excluded and which content remained untouched.

### P02. Benchmark and homophonic solver improvement

**Question:** Can we recover a text known to have been encrypted within this family?This is the first cryptanalytical implementation task.

Create English positives from multiple authors, separated from the training of scorers, with 52/75/99 codes, different distributions of homophones, seeds, lengths and degrees of repetition. Include copy-mounted prose and rare characters/codes, recording coverage between training and testing. Calculate the identification limit due to unseen codes; do not confuse this local impossibility with optimization failure.

Candidate improvements: incremental score of ngrams, restarts, exchanges and group movements, frequency startup, beam search or word components with explicit complexity. Start with classic improvements before introducing a neural model. Using two independent scorers; text generic model cannot rewrite the decoded output.

Serialization zero restoration does not demonstrate that there are null symbols. If you test deletions, inserts, or variable segmentation, specify a generational model, exception budget, and complexity penalty; do not delete characters manually until English appears. These scenarios require own positives and measured power separately.

Adjust everything only in development positives. Then freeze algorithm, budget, selection and scorer for external qualification. Proposed operational gate to register before execution: at least 95% of the correct letters in at least 90% of 30 or more independent fixtures by relevant scenario. Report accuracy, coverage and failures, including when the gate is not reached. This qualifies the scenario, not all homophony.

**Delivery:** re-executable benchmark, true keys and budgets per instance. **Gate:** no family exclusion as long as the recovery of compatible positives is insufficient. The current result of 42,6% does not pass.

### P03. Generating model of modules and variants

**Question:** Do books require language to explain their regularities, or does an assembly without plaintext predict the same effects?

Compare assembly by copy, Markov and encrypted language with reuse of reasons. Penalize model, dictionary, selection, exceptions and residual data at cost of description; also measure log them out of the family of reasons used to learn the model. Do not extract the dictionary in the test.

In parallel, model the 106 divergent maximum stretches and the 56 variable contexts without counting overlapping windows as independent observations. Test the choice of homophone by context, position, module border and state by symbol. Compare with baseline that only copies fragments. Enumerate alignments of zeros compatible in sensitivity analyses; do not select the alignment that produces the most attractive word.

Nulls preserve symbols, marginals, and motifs according to the tested model. Mandatory positives include actual encrypted prose and encrypted copied prose: the copy is consistent with meaning. Evaluate both before applying the criterion to books.

**Delivery:** predictors of modules/variants, MDL competition and positives. **Gate:** gain outside adjustment families, demonstrated in controls. A generational explanation without message shows sufficiency, not universal absence of message. Predicting new code is mechanical advancement, not translation.

## Lot B — Gate-conditional searches

### P04. Apply qualified homophonic search to books

Depends on P01 and P02. Treat local held-out sets already examined as screening/development, do not reopen the same set as prospective confirmation. Select parameters in discovery and repeat the entire search in each null, with the same budget and distribution of restarts.

Use nulls by codes, bigrams, and modules; confirm that held-out set actually vary. The current Euler can leave short books unchanged; this should be included in the effective power. Make 99 replicas in the exploration and 999 in the confirmation of frozen candidate, if there is justifiable signal. Control the selection between families and scorers by statistics of the maximum or procedure previously defined, without stopping early when p gets low.

**Gate:** long and coherent literal reading, performance beyond controls, no book repairs, and external predictions with frozen algorithm. A small or higher p English score is not translation. A failure delimits only the family, parameterization, sources and power effectively tested.

### P05. Codebook and source/modality segmentation

It depends on P01. Initially keep the Chayenne answer on the book-compatible route; study Knightmare, shouting and polls with word/morphem hypotheses without imposing that they all belong to the same mechanism. There is no new official gloss accepted in the audit. Community codes will be candidates with origin and degree of attestation per entry, never training truths.

Compare segmented and whole group models, dictionary costs, and semantic alternatives. The context of an interview may suggest a hypothesis, but may not provide a non-existent translation. Do not use the English comment of Avar Tar as a plaintext of the poem. Do validation leaving entire sources out and controlling substrings shared between them.

**Gate:** predictions of words/phrases not used in the adjustment with external evidence; equally compatible codebooks prevent claim of identification. Solving a phrase does not mean solving 70 books. Test transfer to books only later as a separate hypothesis.

## Historical and matrix line in parallel

### P06. Date skulls, names and books separately

The `tibiamaps/tibia-historical-map-data` repository, in the snapshot examined, does not serve to extract skulls: it contains minimal maps, not inventory of objects, and does not cover 8.6–8.7. versions Sprite files/client settings also do not provide by itself the objects placed in the room.

Search for catchable, videos or map extracts with objects in three windows: before 23/08/2010, between 23/08 and 08/12, and after 08/12. Register version, coordinates, origin, date of capture versus publication, visible/hidden piles and possibility to move objects. Crossing independent testimonials and locating the room by geometry without assigning objects to minimap pixels. Also compare the book numbers themselves at times, if there are authenticable transcripts: creature change, matrix change, and book recoding are three distinct events.

The general dates found are 107 days.  This does not prove the time of editing the matrix or its cryptographic connection to the name. Access to official announcements was by indexed text; the limits are in the source log.

**Delivery:** cell table/quantity/source/date and corpus interval per season. **Gate:** only affirm historical coordination when the evidence to discriminate is available. Unavailability of files is a result of sources, not rejection of the cryptographic hypothesis.

### P07. Matrix as additional mechanism without arbitrary seeds

Depends on specific mechanism and P01; the force of the connection per season depends on P06. Do not repeat Hill 26/29, Vigenere with the names or 53 already negative functions. Do not enumerate freely LFSRs, transducers and PRNGs until a word appears: the number of choices can adjust noise or repeated motifs.

A first possible small family is read in 4×4 blocks: fixed order obtained from the matrix values, documented tiebreaker rule, listed geometric orientations and declared tail treatment. Another family should only enter if a model of P03 predicts selection of homophones by state. In any case, freeze fully states, seeds, exit banks, reset, directions, alphabet and limits before opening validation; charge its complexity and use comparable control matrices.

Keep BEHOLDER/BONELORD out of the setting and scorer. A single pair supposed 3478→name is subdetermined and can be attended by a simple manual table. Require predictions on other independent items and texts. If the number of books did not change when the matrix changed, the mechanism needs to explain why the rest of the reading remains consistent, rather than just being adjusted to change a name.

**Gate:** Gain out of adjusted motifs and independent literal predictions, with fixed parameters and replicas on nulls equally optimized. Matrix change is not, by itself, proof that it works as a key.

## Practical order and decisions

1. P01 and P02 first; start P03 and search for P06 in parallel.
2. If P02 passes, run P04 with frozen budget; if failed, improve the positives without announcing homophony exclusion.
3. P05 depends on the quality and quantity of the samples, not on the belief in two universal systems.
4. P07 is a small search conditioned by the mechanism, not the mandatory center of the entire next round.
5. Each batch records exact hypothesis, seen data, dependencies, parameters, controls, cost, failures and stop criterion before running.

The main criterion remains a reproducible algorithm that manages English coherent in independent content, without free anagrams or repairs per item, with verifiable external predictions and replication by another implementation. A result in a different language requires the same rigor. The scientific alternative is not to prove that a sequence does not mean anything under any possible key: it is to exclude explicit classes with measured power and compare generational explanations. No evidence of this review yet meets the translation criterion.


Execution update: the [round four](round4.md) qualified V2 in new authors and applied the search to the books with complete controls. Copyed prose still revealed flaws; algorithmic priority comes to this condition, keeping new test data separate. There was no validated translation.


Update after the [fifth round](round5.md): the new qualification in copied scenarios passed, and the statistics of the books exceeded the three null local ones. There is still no validated readable prose. Prioritize signal separation by modules, independent consistency criterion of tetragrams and unpublished external data; do not transform high score in the same held-out displayed in translation.

Update after [sixth round](round6.md): Modular inventory does not cover the held-out with reasons of eight or more codes; this control does not identify the origin of the signal. The independent lexical criterion failed in the external qualification and the 70 fixed readings did not yield long candidate. The zeros audit revealed that the pipeline depends on imported tokenization. Priorize now classification of raw→tokens in positives with rules of known zeros, evaluated borders separately from plaintext and nulls with the same budget. Then test small frozen contextual families without choosing parses by isolated words. Continue collecting authenticated external pairs and qualify a new coherence measure before selecting new keys.

Update after [seventh round](round7.md): two versions of exact parsing have been evaluated in key/emission qualification provided in new authors. V1 and V2 fail in global gate; V2 improves paired baseline 211→220/240, but only 185 plaintexts are accurate. Do not confuse partial qualification of scenarios with key recovery or validation of 469. V1 failures have a strictly higher wrong objective than the truth; more attempts of the same parser do not solve.

Prioritise verifiable border/zeros restrictions and a stronger external model, with explicit names, omissions and collisions. Compare code/state default rates without counting copied modules as independent observations. To search key and targeting together, build your own qualification with the hidden key and a common goal, before applying to new books. Keep current models and results frozen, including negative results.

Update after the [eighth round](round8.md): the exact test of 15 families considered all 79 alignments of fixed streams. Thirteen have forced contradictions. Two window tables reproduce discovery, but the seven held-out events have no visible entries, allowing 64/128 extensions that agree with training. The beginning of the 30/64 books requires information beyond past with common reset; in the book 6, the cycle of 16 and the previous code are not enough.

Maintaining these conditional limits: another tokenization, lookahead or additional state were not excluded. Prioritizing the provenance of borders/digits and explicit hypotheses of initial/length state, with complexity and copy controls. [position in the plan](plan_status.md) records four outstanding main fronts within seven already initiated, in addition to dependencies and final validation.

Update after [ninth round](round9.md): the 18 state/metadata families were incompatible with all 18 accepted positive controls. Closing the expansion of this grid until a verifiable serialization rule appears. The `book_positions` field was excluded as location: its generator calculates offsets in text, and the inputs do not match the current master either. The list of shelves remains metadata community, with preserved copies.

P01 has gained two textual confirmations of the digits, without new plaintext attested. The attempt to playback of the 2007 recording remained in human verification; no frame has been inspected and P06 remains open. Prioritise primary sources and glosses by modality in P01/P05, plus another historical capture accessible for P06. The count of four outstanding main fronts remains, with no guaranteed estimate of rounds until translation.

Update after [tenth round](round10.md): Kharos 5159564611's external book was checked in 137 digits, outside the 70 training texts but already public. The copy parser with imported borders passes 30/30 positive by threshold and leaves 27/28/81 digits without reconstruction in 8/12/16. A raw coverage of 14 parts includes 7 parts without compatible code borders; it is not English transcription.

The revision of 11 source entries did not produce new long number/English pair certified. Keep 1/486486 as contextual references without expanding them by substring. P05 needs new external meanings; the copy parser is only a limited component. P06 did not gain authenticated capture of the matrix.

Exploratory word audit confirms the anagrams 3478/4378 and 345/453, without literal reversal. The control that preserves multi-assemblies maintains the result; therefore, it does not identify ordering or semantics. The token 67538 is shared between poem and poll, remaining meaningless attested.  Register these restrictions in future vocabulary hypotheses without using them as glosses.

Update after [eleventh round](round11.md): Two copy codecs with explicit costs discriminate borders/cuts in 119/120 paired synthetic targets, including shuffled codes. In Kharos, complete codes cost 277 bits against 286 from raw format, library-conditioned/shared annotations. The winner still transmits 13 digits literally, without semantic codes. Previous coverage in 14 pieces does not identify authorship cuts.

Close the ad hoc expansion of compression codecs without new verifiable clue. P03 has gained a mechanical restriction and controls, not a translation or proof of message absence. Prioritise external evidence of meaning/serialization in P01/P05 and checkable historical capture in P06. Four outstanding main deliveries remain, in addition to integration and final validation.

Update after [12th round](round12.md): the exact equality of the histograms of Kharos and ID22 has been reproduced, but the conservation of the imported 70 codes fails with preserved forms and also with free omissions. Exhaustive DP and 54.740 independent omission patterns agree on zero solutions. The relevant mechanical controls pass, with 28/30 exact unique recoveries.

The official sequence Your True Colour adds 21 digits to the external inventory without gloss or blind semantic validation. The quiz alternatives are not translations. Do not expand the conservation model with free exceptions. A concrete transposition/serialization rule will need to predict external data and have its own qualification; continue seeking attested equivalences and historical material.

Update after [thirteenth round](round13.md): columnar transposition without padding, any order of 2–32 columns, two operations and global reversals does not relate ID22 and Kharos. No column starts the output in 248 parameterizations, confirmed by certificates from another code that builds the grid by lines. The infer goes through the known pairs at all widths; this is not just an attack on the cipher or evidence that one of the books is plaintext.

Close this columnar relationship in the frozen band without extending it after the result. On the matrix front, prioritize verifiable historical capture of the room again, with hidden quantities and date/version. Semantics continues to depend on pair or rule of independent origin; there was no advance in externally confirmed meaning or closure of one of the four main deliverables pending.

Update after [fourteenth round](round14.md): the old table is confirmed as text archived in 26/12/2008, with two CDX payloads that repeat the same post. This does not authenticate the status of the map on that date. The later visible setting appears in accounts assigned to 10–11/4/2010, before the rename, but these comments did not win a file prior to the event in this collection.

The temporal coincidence was weakened, not demonstrated. Preserve the lower cell as unknown; the reports explain doubt, and detM(x,y)=−18 does not depend on the two positions questioned. Do not complete cells by English, by the determinant or by an association with the creature's name.

P06 has gained old documentary attestation and useful restrictions, but still needs an observation dated from the actual quantities. P01/P05 continue to seek explicit external equivalences without promoting comments or proper names to plaintext. None of the four main deliveries have been closed.

Update after the [fifteenth round](round15.md): 1,860 configurations of 3×3/4×4/5×5 matrices using names and 3478, 150 exact positive controls and 468 searches on null controls were executed. No translation appeared among the leading candidates or in external predictions. Eight-letter cyclic passwords produce singular 4×4 matrices; extending the tables with uniform borders of zeros or ones also fails to produce an invertible 5×5 key. This does not rule out dimension 5: physical counts are still missing.

The conditional hypothesis of four digraphs adjusts 3478 per construction, covers 35,49% of digits and does not predict meaning attested in other examples. Lookup by counting cells indexed by 3,4,7,8 fails in 24 tested guidelines; do not confuse this with excluding positional or multilayer lookup.

Do not expand Hill fillouts or passwords without a new independent clue. Prioritise the distinction between letters codes and syllable codes/words/ entities, comparing books and speeches under a finite model of segmentation and reuse controls. NPC 1→reference to Tibia and 486486→self-denomination remain entity anchors without full gloss. P06 continues to need quantities and date capture; P01/P03/P05 remain open.

Update after [sixteenth round](round16.md): The inventory of 45 numeric groups is only decodable, but no book has complete segmentation in this vocabulary. 31,73% coverage drops to 6,50% when removing 0,1,67; it is not translated percentage. Conditional gains of 41/38 bits disappear without the two screams copied, and no model pays its own dictionary.

The library's 20 digit cry ends within the imported code 43 in the six copies; four begin within 27 and two bordering 78. The surrounding streams differ in the first part. Seven certificates reconstruct these emissions and the occurrence aligned with the other cry. Do not complete the NPC text with the book's neighbors nor treat these copies as a single crib vector.

The 180 controls qualify only parsing with dictionary provided and detection of ambiguity. Before inferring new units in books, qualify a model with hidden vocabulary and known borders, under copy and separate authors. Keep independent semantic pair search and the uncertainty of imported codes. The four main deliveries remain open.

Update after [twelfth round](round17.md): periodic models, BPE and BPE+unigrams were evaluated with vocabulary/key/hidden borders. None cross the eight gate cells in new authors. Unigrams improves the variable codes without copies, but F1 of spans is in 0,825; with copies, 0,568. Do not apply these models to the corpus as if they recovered real units.

In the double-digit code copied controls, the MDL selector prefers width 12 in 30/30 cases. Two prefix-free keys of 64 drives, all observed 35 times, also have equal cost and incompatible borders in the same data. They are explicit identification/objective failures, no evidence of translation or that 469 is empty of meaning.

Prioritise external restrictions and diversity of contexts that distinguish units of recurring combinations. A new version of segmentation needs another qualification; increase merges after consulting these results does not create independent testing. P01/P03/P05/P06 remain open.

Update after [Eighteenth round](round18.md): Solver preserves all keys of a given family and only predicts cuts by consensus. In 30 controls, repeated full pairs preserve 3^32 keys;128 new recombinations identify the key in 30/30 cases.32 valid frames of different types also suffice, while a false clue can delete the correct key silently.

The family is side information, has not been discovered in 469. The conditional census of parses also remains broad:9600 forKnightmare with existing frames, approximately 3 and 20 for the poem byAvarTar in the inventory 99. Do not convert these counts into probabilities of English or accept the format as demonstrated.

Prioritise new combinations that separate snippets always copied together and reliable external restrictions for a family effectively based on the game. More frequency without new structure can be ininformation. Limited source review did not bring new English pair; the four deliveries remain pending. 17 round learners continue without scientific permission to use for new book readings.

Update after [19th round](round19.md): no direct projection of the three columns of the public paste accepts 737→469; conditional controls of this family are not applicable. Do not expand arithmetic operations without independent documentation of the function of columns. The community association between photo and archive remains unauthenticated.

Chayenne's concatenated speech has a single cover for two sections of the books, in the court 36+13, equal in discovery 68 and in all 70. They are. 11 and nine addresses, no 99 independent evidence. 802/999 new pairs copied, the generator cut is also unique. The criterion recovers the reverse order equally; does not assign English. No right occurrence preserves both extremes in the imported alignments. Prioritize historical captures dated and recombinations attested before assigning copy direction, units or meaning. P01/P03/P05/P06 They're still open.

Update after [20th round](round20.md): the three priority texts were directly decoding under seven decimal codecs with fixed digit permutation. No key in the 7.713 vocabulary words; complete real searches. Chayenne was also tested without internal spaces, with a key shared between the two fragments. 490 synthetic fixtures preserved the true key; this qualifies the conditioning mechanism and retention, not general English identification. No key reached the real transfer.

Prioritise families of syllables/morphemes and context-dependent codes, with a qualification prior to the assignment of English. In Avar Tar, use the relations with 639 and the external occurrence of 67538 as numerical restrictions; in Knightmare, require a single rule for all groups and transfer; in Chayenne, control the copies of books. Absence of word in non-lexicon rules out a language. P01/P03/P05/P06 remain open.

Update after the [round21](round21.md): the search between 96 settings with periodic decimal key and dependence of the previous digit passed the delimited lexical benchmark, but did not find key to the priority texts. The 12 cases of Chayenne that reached the limit remain inconclusive. Do not interpret the absence of key in the vocabulary of 7713 words as absence of language. The correct phase and the previous state need to be preserved in the transfer; results of the adjustment phrase itself do not validate meaning.

Prioritise an external vocabulary of pronunciations/morphemes before testing larger units, with hidden vocabulary qualification and control of missing terms. Do not extend periods indefinitely due to exits that look like English. The four main deliveries and semantic validation remain open.

Delimited computational pendency: completing the 12 continuous Chayenne models (A=0/A=1, periods 6/7/8, feedback 0/1), preserving the corresponding controls. This is distinct from expanding the family after observing the results. All models with word restart have already ended in the tested lexicon.

Update after [round22](round22.md): the 12 Chayenne continuous models have been completed by exhaustive search, with cover identity in 10^p. There is no key in the lexicon/tested models; the 456 corresponding adjustments of the 38 controls have also been completed. The computer to-do of the 21 round is closed without further translation.

The 13 digit snippet admits up to 59769 keys in a configuration; none simultaneously explains the remaining 36 digits. This does not equal coherent English or blind validation. In 360 positives, 270 have unique key and only 35 have unique word paths. Prioritise larger units with external vocabulary, control of absent terms and pre-play qualification. Do not increase periods of the same family without new clue.


Update after [round23](round23.md): CMUdict fixed and four unit rules per digit executed. Avar is incompatible with all assumed borders; Knightmare has three complete rules without key and a limited letter search with 1.769 lexical keys. The six possible adjustments of 3478 aBEHOLDER/ BONELORD do not explain all speech. Chayenne remains without complete transfer because the digit 2 does not appear in Knightmare.

The immediate priority of P02/P05 is the informational qualification of units: 40/40 synthetic lists reached the budget, without recovering the true key. Fixing controls with all the observed digits, more distinct contexts and vocabulary/names/homophones explicitly separated before further adjustments. Compare preserved/hidden word borders only with new protocol. Do not enlarge the lexicon after reading outputs, nor promote single words as translation. Zero 152 include 24 limited searches; do not infer significance from them.

# 17 round — hidden vocabulary segmentation

**No method passed in the gate for application to books.** 288 development adjustments and 360 qualification adjustments were executed, with 720 paired target reviews. Vocabulary, key, number of units and borders were not provided to the learners. No new reading of the corpus was produced.

The main result is a demonstrable failure of the compression criterion: in the 30 copied controls whose true code has two digits, the selector chooses width 12 at all. Better compressing does not necessarily identify the correct drive. There is also a certificate of two different dictionaries, both with 64 drives, same cost and same data, but incompatible borders.

## What changed in relation to the parser of the round 16

The 16 round provided the complete numerical dictionary to the parser. Now the learners' API only receives messages of frozen digits and parameters. The real key stays in the generator and scorer; the learning module does not read English files, lore words, imported codes or true cuts.

Three families were compared:

1. **Fixed width:** choose between 1–12 by entropy of the tokens plus storage cost of the dictionary/counts, with reset by message and preserved tail.
2. **BPE:** melt the most frequent adjacent pair without crossing messages;maximum length 12 and budget 128/256 units, including the ten digits.
3. **BPE+unigrams:** use the BPE units as candidates and do eight rounds of Viterbi reset, with frequencies, softening and amortized cost of the dictionary. Choose the snapshot with the lowest common purpose of training.

The goal is inspired by MDL: optimal entropy plus cost of strings and counts. **It is not a new self-sufficient binary codec**, nor English scorer. The interpretation of numbers remains unknown.

## Development, freezing and qualification

The development used eight base cases of Baum/Barrie, already exposed in the project, in two emission families and two training styles:32 sets. Each evaluates nine configurations, totaling 288 adjustments. The grid includes original weighting or deduplication of messages, in addition to the two BPE budgets.

The selection maximizes the F1 average of borders/spans in the worst cell, then the overall average, with registered tiebreakers. BPE256 and 256, unigrams were chosen both with deduplicated messages; the periodic selector is baseline.

Code, protocol and sources were fixed by hashes prior to development. The selected parameters and development result were linked in a second manifesto  before opening the qualification. The freezing was local; we did not present it as a prior public record. No parameters were changed after the qualification results.

Qualification authors, **Oscar Wilde and Edith Wharton**, are new to the project and did not choose the parameters. Project Gutenberg's full texts have been preserved with headers/license, URLs and hashes. 30 base windows can overlap; they are two authors, not 30 independent sources. Each case/family receives a new key. Styles and targets are matched:60 keys,120 training sets and 360 adjustments between the three apprentices.

The real families are:

- **Character units with two-digit codes:** 26 distinct random codes, preserved zeros;70 messages from 80 letters.
- **Word units with 3–8 code digits:** 64 prefix-free key frequent words;70 messages from 32 drives. The generator filters other words, preserving the relative order: **is a filtered flow, not grammatical prose**.

The copied style selects 16 chunks with replacement and reuses them to assemble up to 70 messages. In qualification, this leaves 12–16 distinct messages. The style without copy-based assembly contains 70 distinct messages, although it retains natural repetitions.

Each target has eight later messages, restricted to true units seen in the training. A paired version exchanges the units, preserving the histogram and changing the order. Permutation is positive border control: grammar is not required to decode a fixed emission key.

There is no omission of zeros, homophony or transposition in these fixtures. No robustness to these mechanisms or open vocabulary has been qualified here.

## Results

F1 average in the later targets; each entry shows **exact unit borders/spans**. Borders of start/end of message are deleted from F1 not to inflate the hit. The eight documents keep separate identities.

| Real Emission / Training | Periodic | BPE | BPE+unigrams |
|---|---:|---:|---:|
| Two digits / no mount | 1,000 / 1,000 | 0,667 / 0,245 | 0,740 / 0,384 |
| Two digits / copied | 0,283 / 0,000 | 0,739 / 0,384 | 0,880 / 0,697 |
| Variable/no mounting | 0,300 / 0,000 | 0,720 / 0,524 | 0,928 / 0,825 |
| Variable / copied | 0,119 / 0,004 | 0,653 / 0,429 | 0,761 / 0,568 |

The gate requires borders F1.95 **e** spans F1.95 in at least 27/30 cases, in each combination of emission, training and target: eight cells per apprentice.

The baseline passes 30/30 in the two two-digit cells without copies, failing in the others. BPE doesn't pass any cases. Unigrams pass only 1/30 in the variable cell, without mounting and with permutated target; in the other cells,0/30. **No pipeline is eligible for the default application to the game.**

In the two-digit permutated target with copied training, unigrams reach 0,958 average at borders, but only 0,881 in spans. Therefore neither a F1 of borders above 95% authorizes to treat the units as recovered.

In the variable codes with copies, unigrams have average 0,959, boundaries recall but 0,633 accuracy: introduces many false cuts. Around 79,9% of the true target units appear even as strings in the candidate vocabulary. Without copies, this coverage rises to 92,1%. They are learning diagnoses, without English meanings associated with the units.

## Why the best cost can choose the wrong cut

The copied character controls have 160 digits per message:80 real two-digit codes. The baseline chooses 12 width in 30/30 cases. All its internal cuts are at true borders, but group six characters per unit. The border recall is in 13/79 and no span matches a true code; the four-digit tail is preserved.

In the first two cases, the objective strictly favors the wrong solution:

| Source | Objective with true width 2 | Target chosen with width 12 |
|---|---:|---:|
| Wilde | 23.853,50 | 19.515,24 |
| Wharton | 23.554,16 | 19.528,69 |

The width 2 is used here only as a known truth of diagnosis, not as information given to the learner. More restarts of the same selector do not correct this preference of the goal. This does not prove that the game uses width 2 or 12.

## Underdetermination certificate, even with 64 observed units

A post-qualification example strengthens the default abstract certificate:

- DictionaryA contains `1234`, `5678`, `9012` and 61 shared drives.
- DictionaryB contains `12345`, `678`, `9012` and the same 61 units.

Both have 64 inputs, are prefix-free, use only lengths 3–8 and explain the same 70 messages, each with 32 drives. **All** 64 drives from each dictionary appear 35 times. The goal of both is exactly 15.745.

Still, the same raw `123456789012` has the cuts:

`1234 | 5678 | 9012` or `12345 | 678 | 9012`.

A new combination, `12349012`, is accepted by A and not by B. The full certificate includes the data and the two analyses. It does not use invented English words. It shows that unique parse **with known key** does not identify the key or borders when the vocabulary is hidden. It is a counterexample of the class, not a proof that the actual 469 data has this origin.

## Decision and next experiments

Register power failure and keep models out of new translation searches in 469. The mission did not win a validated parser raw→units. There was also no general rejection of ciphers by words, syllables or concepts.

The next model needs restrictions that distinguish units of recurring combinations: diversity of contexts, external evidence of borders or meaning, and representation of alternative segmentations. Do not automatically enlarge merges until a word comes out. A new version should have its own qualification without reusing these results as prospective confirmation. P01/P03/P05/P06 deliveries remain open.

## Play

`make round17` fully repeats the 288 development adjustments, checks the selection without modifying files, remakes the 360 settings and 720 ratings of the qualification and confers the certificates. No game data is adjusted. `make test` includes independent Viterbi tests, borders between messages, tails, metrics and equivalence of the two dictionaries.

The benchmark script refuses to reopen the qualification as a new test when the result already exists. Use the replay. The result manifest links code, documentation and outputs; times and logs are variable metadata.

Artifacts: [development](../results/round17_development.json), [qualification](../results/round17_qualification.json), [diagnosis/certificate](../results/round17_failure_diagnostics.json), [protocol](../data/round17_protocol.json), [sources](../data/segmentation_reference/SOURCES.json).

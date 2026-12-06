# Round 35 — E2 qualification and cycle closure v3

27/11/2026. Base: `9672fa09bed19aaff8d4909a513a455152969150`. **No new translation. The M1 method did not qualify; the result of the mission remains I — inconclusive.** The [completion dossier](mission_conclusion_v3.md) adjudicates the six steps, including dependencies that have not been triggered.

## Hypothesis and protocol

Hypothesis H127: a search with limited width, dictionary restrictions and English scoring manages to select the correct key in the family that admits 153.174.074 lexical keys to Knightmare. Before applying to the game, we require recovery in known text controls, whose response does not enter the solver.

The [protocol](../data/round35_protocol.json) fixes non-empty emissions from one to three letters per digit, word borders provided, the CMU lexicon of the R23 and word unigram/bigram scores.  This approximates frequency and succession of words; **is neither a syntactic analyzer nor a measure of meaning**. The model uses Alice, Frankenstein and Pride and Harm.

Two configurations were fixed before the results: beam 64 and 256. The second uses other 30 natural snippets; it is not an adjusted attempt after observing the first. Adjusted limits: 300.000 local lines per group, 20 million compatibility checks, one million depth extensions, 30 internal seconds, 35 external and 4 GiB address space. When reaching limit, no key is declared. Confidence uses score difference between retained keys without claiming exhaustive singleness.

The [pre-execution](../data/round35_prerun_manifest.json) and [Implementing](../data/round35_execution_manifest.json) manifests fix inputs and code. Hashes document integrity; do not prove external blinding.

## Benchmark data and limits

We selected 60 excerpts from seven words by Dracula and Moby Dick, 15 by author and configuration. They are segments delimited by punctuation after normalization; we do not claim that all are complete sentences. The books were already known in previous benchmarks, but the excerpts/fissures of this round are new and the authors do not participate in scorer training. None of the 60 normalized segments fully coincide with a training sentence.

The encoder was fixed before the solver: pairs mergers, up to three letters per unit and seven to ten distinct units. Of the 181 segments examined, 60 were selected, 78 received no inventory by the greedy encoder, 42 contained words outside the lexicon and one was duplicated. This limits the coverage; it does not prove impossible to represent the other excerpts by another encoder.

Each excerpt generates paired conditions: seven words, triple repetition, removed spaces, synthetic name outside the lexicon, missing digit, uniform control and shuffle within groups. There are also 30 pairs CAT/RAT ambiguous by configuration, built with three molds. **480 cases do not equal 480 independent observations.** The ten held-out probes of each base are new combinations of units, not English prose. They measure key transfer; English is evaluated separately in the recovery of the input stretch.

## Qualification results

| Scenario, 30 cases by configuration | M1/64 | M1/256 | Interpretation |
| --- | ---: | ---: | --- |
| Natural Excerpts of Seven Words | 0 passed | 0 passed | Required 27/30; all reached limits |
| Trench repeated three times | 0 | 0 | Repetition did not produce recovery in this procedure |
| Name outside the lexicon | 0 | 0 | Not qualified for this scenario |
| No spaces | 0 | 0 | Explicitly not supported; no search initiated |
| Uniform, false acceptances | 0 | 0 | Abstention in all cases |
| Shuffled, false acceptances | 0 | 0 | Abstention in all cases |
| Absent ambiguity/digit, false certainty | 0 | 0 | Abstention in all cases |

In total: **418 limited adjustments, 60 unsupported cases and two cases without candidate in beam**.  None of them have returned an accepted candidate. For each negative control, the exact bilateral binomial range of 95% with 0/30 events is [0; 11,57%], conditioned to the benchmark generator.  This zero is vacuously safe because the method abstains from everything; it does not demonstrate useful discrimination. Nor does it allow us to conclude that the scorer rejected a correct translation after thoroughly examining the possibilities.

Executions consumed 235,812 CPU seconds from subprocesses; counting includes positive, negative and flaws. [All results](../results/round35_qualification.json).

### Preserved technical incident

The parent process was paused when considering a change, but the pre-declared V2 configuration had already begun. The change **was not made**; the process was resumed with the same parameters. The pause affected `v2_name_oov7_02`, originally registered as external timeout of 47,178 seconds.

This single case was rerun without change: reached the extension limit in 1,386 seconds, with 1,382 CPU seconds. The decision remains identical, without candidate or acceptance. The original result remains byte a byte; [technical replay](../results/round35_technical_replay.json) stores both. The pause is not hidden from the times, it is not a third setting and does not authorize discard failures. Clean playback uses this documented replay to compare the cause of the limit of this case.

## Diagnosis with the known response

As the searches were limited, it was not enough to assign failure to the language or scorer. We then set a [posterior diagnosis](../data/round35_oracle_protocol.json), which intentionally receives the true answer. **It is neither blind recovery nor qualification of a second decoder.** Tests the identification under the same model and score, without adjusting the messages of the game.

In all the 60 excerpts, we looked for: another segmentation that produces exactly the same English, but alters a probe; or replacement of the emission of a single digit that keeps all the words in the lexicon, has a score equal or higher and alters the transfer. The search for segmentations had 100.000 states per case; none reached it. Absence of witness in this neighborhood is not proof of global uniqueness.

| Found | Cases by 60 |
| --- | ---: |
| Another key with even English input, but different transfer | 30 |
| Changing an issue generates equal or better score and different transfer | 54 |
| At least one of the two witnesses | 55 |
| True English below the acceptance threshold | 3 |

The categories overlap. They are **84 witnesses**, verified by separate code: literal emissions, lexicon words, recalculated score and divergent probe. The diagnosis took 2,581 seconds of CPU. The five cases without witness remain unsolved; there are not five recovery successes. We do not claim that any lexical alternative is consistent English, that all divergence exceeds 5% of the letters or that all alternatives are achieved by the beam. The witnesses demonstrate a lack of unique identification by this criterion; increasing only the search ability does not provide the absent restriction.

An example **of benchmark, not Tibia**: in “what is it that wrong with her”, the `0=o, 1=ng` and `0=on, 1=g` emissions, keeping the others, reproduce the same passage. Probe `37891` receives `riesng` or `riesg`. They are test strings without semantic pretension, which show how invisible boundaries prevent inferring transfer from a perfect sentence.

[Complete witnesses](../results/round35_oracle.json) and [internal independent verification](../results/round35_audit.json).

## Decision and reproduction

H127: M1 suspended after two unqualified settings. H128: confirmed the existence of the ambiguities certified in the declared model. No conclusion of universal impossibility, validated community translation or original generation without text. No candidates for Avar Tar, Knightmare or Chayenne were produced in this round.

E3 is not triggered: M1 does not qualify, E1 did not bring new semantic anchors or mechanisms, and no new certificate motivated another family. E2's second wave is dispensed; the plan does not require inventing a restriction to occupy it. E4 does not have an eligible original artifact; E5 does not have an independent candidate and reference. These steps receive an explicit disposition, without pretending that conditional searches or validations have been performed.

```sh
make round35       # hashes, scenarios, decisions and witnesses; offline
make round35-full  # rebuilds fixtures/model and repeats the 480 cases and diagnostic
make test
```

The model derived from 2,5 MB does not need to be versioned: it is reconstructed of the public texts fixed and conferred by SHA256. The E audit6 in clean copy repeats R30 (corpus and historical), R33 (main account and 100 small cases), R34 (source registers), all R35 and the test suite. [playback record](../results/round35_clean_replay.json) contains commands, times and hashes of the logs. Clean copy means public files without caches, clones ignored or pre-generated model, on the same machine; not external revision. **330 tests; none of the 903 snapshot files have been changed.** Fixtures and model have been regenerated identically; all the 480 cases and 60 diagnostics have been reproduced. [final dossier](mission_conclusion_v3.md) informs the result effectively obtained and the finite criteria of reopening.

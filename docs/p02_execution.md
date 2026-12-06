# P02 executed — homophonic solver qualification

**The solver improved substantially, but the overall rating failed.** It passed in five scenarios; in the sixth, 99 codes with unequal distribution, 26/30 fixtures passed, against the previously fixed minimum of 27. The result was not rounded or the criterion changed after consulting the output. P04 remains blocked for this version.

## Implementation and separation of data

The new C++ component evaluates only the tetragrams affected by each code change. It uses reassociation, code changes, exchange of letters groups, restarts and reheating, with frequency regularization. Its goal, development and numerical audit are in [fast_homophonic.md](fast_homophonic.md).

Alice, first 80%, is the scorer adjustment reference.  Frankenstein was used for development, and also as a second scorer **only in the evaluation**, never to select the key. The qualification uses 30 contiguous and unsurpassed excerpts, 15 from Austen and 15 from Conan Doyle.  Each stretch has 5.668 training letters and 1.024 test letters, divided into 128. sequences The same 30 sources are reused in the six scenarios:180 adjustments do not equal 180 independent texts, and contiguous excerpts from the same author can share style and phrases.  They are not independent authors 30.

The true keys are random and distinct from the algorithm; the code IDs do not reveal the letter. All 26 characters have disjoint homophones. The 52/75/99 scenarios codes use balanced or unequal allocation. The report includes code coverage seen in training and unseen test positions.  These positions are not declared as proven key recovery.

The `data/homophonic_benchmark_protocol.json` protocol was frozen before qualification, with C++ hashes, wrapper, harpiness, text and Alice reference. 8 reboots×100.000 iterations, temperature 12 and frequency weight 2, with 100 code slots and two workers were used. The final run took 272,59 seconds on this machine, without counting development. Implementations and sources were checked again after execution. The old module `cipher_battery.py` that creates the scorer remained identical to the previous scientific commit.

## Result of qualification

A fixture passes when it recovers at least 95% from the 1.024 held-out letters. Each scenario requires at least 27/30 approved fixtures; the global version requires all six scenarios to pass.

| Codes | Distribution | Approved Fixtures | Average of correct letters | Gate |
|---|---|---:|---:|---|
|52|balanced|30/30|99,07%|passes|
|52|unequal|29/30|96,03%|passes|
|75|balanced|29/30|95,25%|passes|
|75|unequal|30/30|98,68%|passes|
|99|balanced|30/30|98,03%|passes|
|99|unequal|**26/30**|86,20%|**Failure**|

There are catastrophic optimization failures in some fixtures, including close to zero; the average per scenario should not hide them. No paired comparison was made with the old 42,6%: that test used another plaintext, reserve length and budget. The new results measure actual recovery of synthetic positives, not translation of 469.

`scripts/qualification_gate.py` recalculates the decision from the entire hits of each attempt; does not trust the aggregate summary. Verifies conclusion, protocol, hashes, scenarios, duplicate/absent fixtures and consistency between counts and accuracy. Its output is `results/p04_gate.json`, `BLOCKED_INSUFFICIENT_QUALIFICATION` status. Three tests check the exact threshold, closed failure and falsified precision rejection.

## Limits and next decision

We did not apply this new solver to the books nor did we produce further attempts on the same tests to transform 26 into 27. The gate failed: this does does not rule out homophony or meaning in the books, and synthetic scenarios are not a complete replica of the unknown real distribution.

A future version can test more restarts, better selection of great locations or more comprehensive external scorer, but it must have new protocol and different qualification data. The 30 open excerpts now become development; they cannot reappear as blind confirmation of a version adjusted to their failures. The development test has already shown that a wrong key can have tetragram score better than the truth, so improving only score is not a sufficient criterion.

## Reproduction

Requires Python, NumPy and `g++` with C++17. support Binary is compiled in `/tmp`, with hash cache and compiler identification; it is not versioned. Texts and their licenses are in `data/benchmark_reference/`. They are snapshots byte a byte, with CRLF and original preserved spaces; `.gitattributes` prevents normalization of these frozen files.

```sh
python scripts/homophonic_benchmark.py --run
python scripts/qualification_gate.py
```

Do not execute `--freeze` on the already frozen protocol. Stochastic executions use registered seeds; numerical times and details may vary between machines. Complete outputs: `results/homophonic_benchmark.json`.

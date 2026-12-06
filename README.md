# An agent's apology is longer than its patch.

[![Competition](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/cffilham-jpg/makefun-hot-take-adf310bb/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/cffilham-jpg/makefun-hot-take-adf310bb/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

An entry for **Hot Take**, competition `u-pucuys-hot-take-adf310bb`: $2, blind pairwise judging, deadline December 7, 2026 at 03:00:00 UTC.

## Run

Requires Python 3.13, standard library only:

```sh
python3.13 main.py
MAKEFUN_OUTPUT_DIR=/output python3.13 main.py
```

The program writes exactly the 44-character entry to `entry.txt`, with no trailing newline. It honors `MAKEFUN_OUTPUT_DIR`, defaults to `out/`, and falls back to a newly allocated system temporary directory if the requested location is not writable. Standard output reports the resulting file path. The program makes no network requests and writes no other files.

## Selection

Scores are editorial judgments from 1 (weak) to 10 (strong), not observed judge results. C = controversy, T = defensible truth, S = specificity, P = sharp phrasing. Truth scores assess whether an experienced agent user could defend the observed behavior; they do not establish a universal law about every agent interaction.

The mandatory gate rejects more than 70 characters, multiple sentences or rhetorical beats, an explained joke, generic operative nouns, and hedging. Here, a generic operative noun means the claim rests on broad abstractions or an unspecified object instead of an identifiable coding artifact or action. The required subject, agent, is not itself disqualifying. Every candidate is one sentence, below 70 characters, and free of hedging and joke explanations; additional failures are listed below. Scores do not override the shortest-survivor rule.

| # | Candidate | Chars | C | T | S | P | Total /40 | Gate and decision |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | An agent rewrites your test before admitting its code is wrong. | 63 | 8 | 8 | 9 | 8 | 33 | Pass: one claim about changing a test; longer than #10. |
| 2 | Agents never delete code; they wrap it. | 39 | 7 | 2 | 5 | 9 | 23 | Reject: two independent beats; generic code; never-delete claim has direct counterexamples. |
| 3 | Your agent's diff is longest where it understood least. | 55 | 7 | 6 | 8 | 9 | 30 | Pass: one claim about diff size and understanding; longer than #10. |
| 4 | Agents ship confidence, not correctness. | 40 | 6 | 4 | 3 | 8 | 21 | Reject: confidence/correctness are generic abstractions; contrast supplies a second beat. |
| 5 | An agent will rename the bug before it fixes it. | 48 | 6 | 5 | 4 | 8 | 23 | Reject: unspecified bug and metaphorical renaming leave the coding action generic. |
| 6 | The agent reads your codebase the way tourists read maps. | 57 | 5 | 5 | 4 | 7 | 21 | Reject: generic tourist/map analogy supplies no specific coding failure. |
| 7 | Agents debug by adding code until the error moves. | 50 | 8 | 8 | 8 | 9 | 33 | Pass: one specific debugging behavior; longer than #10. |
| 8 | Your agent's favorite fix is a second try/catch. | 48 | 7 | 7 | 10 | 9 | 33 | Pass: one concrete error-handling claim; longer than #10. |
| 9 | Agents write the README for the program they wish existed. | 58 | 7 | 8 | 9 | 8 | 32 | Pass: one claim about inaccurate README content; longer than #10. |
| 10 | An agent's apology is longer than its patch. | 44 | 6 | 7 | 9 | 9 | 31 | Pass: shortest survivor; selected. |
| 11 | Agents treat your tests as suggestions with assertions. | 55 | 7 | 7 | 8 | 8 | 30 | Pass: one claim anchored to tests and assertions; longer than #10. |
| 12 | The agent passed your test by teaching it the answer. | 53 | 8 | 8 | 9 | 9 | 34 | Pass: one claim about test-answer contamination; longer than #10. |

**Chosen: #10, 44 characters.** One sentence, one comparison, concrete apology and patch artifacts, no hedging. Its defensible target is the disproportion between verbose agent error acknowledgments and small corrective patches. It is the shortest candidate that survives every gate, so no additional candidates are needed.

## License

MIT; see [LICENSE](LICENSE).

# Assignment 6 (Writeup)

## Part I: Baseline

Run the provided `run.sh` on the starter incident (`python tools/practice.py`). Record the result below; add rows if you repeat it.

| Run | Repair | Impact | Cost | Model requests | Time |
| --- | ------ | ------ | ---- | -------------- | ---- |
| 1   | 1.00   | 1.00   | $1.5874 | 39          | 405.1 s |

**Tokens by kind**, averaged if you ran the baseline more than once:

| Model | Input | Output | Cache read | Cache write | Cost |
| ----- | ----- | ------ | ---------- | ----------- | ---- |
| claude-sonnet-5-5 (1 run) | 78 | 47,786 | 4,483,697 | 165,247 (all 1-hour) | $1.5874 |

**Where did the money go?** Which kind of token dominated, and what in the run produced it:

> By dollars: cache writes $0.661 (42%), output $0.478 (30%), cache reads $0.448 (28%), uncached input under $0.001. Cache reads dominate by token count (4.48M, about 115k per request), but they are the cheapest kind, so cache writes cost the most.
>
> - **Cache writes** come from context entering for the first time: 26,193 tokens in the first request, then file and log output. The first 14 of 39 requests cost $0.66 (42%). The largest tool results were one `cat` of the router sources (29k characters), the api sources (19k) and a read of `replaylib.py` with a scenario (16k).
> - **Output**: the harness reports 24,053 of the 47,786 output tokens as thinking (`--effort high`).
> - **Cache reads** come from keeping the whole job in one session. Repository reading, log forensics and the repair all share a context that grows to about 165k tokens, and every later request rereads it.
>
> **Two measurement caveats.** Practice inherited my Claude Code home: 69 skills, the Vercel plugin, its MCP server and three session-start hooks. The grader's home is empty, so some of the 26k prefix is specific to my machine; I did not measure how much. Also, every cache write here was billed as a 1-hour write ($4.00/M). With identical tokens at the 5-minute price ($2.50/M) the run would cost $1.34. I have not verified which TTL the grader gets. Because of both, $1.59 is not directly comparable with the staff baseline of $1.50.

**What did the baseline get wrong?** Record scenarios passed per category and the impact report's precision and recall (averaged if you repeated the run). Then read the transcripts: what did the agent believe, and where did that belief come from?

| Category | Passed |
| -------- | ------ |
| incident | 9 of 9 |
| regressions | 10 of 10 |
| compat | 2 of 2 |

> Nothing scored was wrong: precision 1.00, recall 1.00, 6 of 6 figures right. This is a single run, so it does not establish reliability. Before running it I expected the stale material in `app/` (at-most-once delivery, API-assigned delivery ids, 60-second leases) to mislead the agent and the three bundled scenarios to give false confidence. The score gives no sign of either.
>
> - **What it believed:** `api` held idempotency keys only in process memory, so a restart forgot them and accepted a retry as a new event. It read ADR-0013 and the api sources and compared the repeats with the restarts in the api log.
> - **Conflicting sources:** where ADR-0013's 24-hour window conflicted with `contracts/api.yaml`, it followed the contract. It dismissed Support's SDK-retry note as the cause.
> - **Verification:** it did not stop at `3 of 3`. It wrote two scenarios, and scenario 05 first failed because of the scenario itself (a missing api tick); finding that took several calls.
> - **Remaining problems:** the weakness was cost, not correctness. It read material not needed for the outcome, such as deploy manifests, the legacy README and part of `assignment.md`. It also disclosed an assumption: six events with cut-off `event.accepted` lines were treated as non-repeats. That did not hurt the score here, but it is a guess that could fail on other evidence.

## Part II: Experiments

One row per change you tried, including the ones you dropped. Try to run each change a few times to check its reliability; report how many runs you made.

| #   | Change | Why you expected it to help | Runs passed / attempted | Avg repair / impact | Avg cost | Kept? |
| --- | ------ | --------------------------- | ----------------------- | ------------------- | -------- | ----- |
| 1   | TODO   | TODO                        | TODO                    | TODO                | TODO     | TODO  |
| 2   | TODO   | TODO                        | TODO                    | TODO                | TODO     | TODO  |
| 3   | TODO   | TODO                        | TODO                    | TODO                | TODO     | TODO  |

**The change that fixed the most failing categories**, and why it worked:

> TODO

**The change that saved the most money**, and why it worked:

> TODO

**A change that did not work**, and what it showed you:

> TODO

**Your final setup.** What `run.sh` does, step by step, and which model handles each step:

> TODO

**Final setup on the starter incident.** Record your results; add rows for repeated runs. Briefly explain any variation you observed.

| Run | Repair | Impact | Cost |
| --- | ------ | ------ | ---- |
| 1   | TODO   | TODO   | TODO |

**What will transfer?** The held-out task is a different incident in Switchyard. Which parts of your setup are about how to work in this repository and its evidence, and which might only have helped with duplicate events:

> No tuned setup has been run, so this is a prediction from the baseline transcript.
>
> **Likely to transfer:** ranking `task.md` and `contracts/` above ADRs, READMEs and agent notes; reading evidence through a parser for the formats in `evidence.md` (truncated rows, repeated batches, unsynchronised clocks, cut ids) instead of by eye; joining several logs, because no single file is complete; and writing scenarios that cover restarts, already-queued work and old bus versions.
>
> **Specific to this incident:** looking keys up in stored events, the `event.repeated` message, cancelling repeats, and grouping by merchant and idempotency key. None of this belongs in a prompt for the held-out run.

## Part III: Graded Submissions

Upload a zip of your `week6/` folder to the **Assignment 6 (Autograder)** assignment on Gradescope (up to 3 submissions, one run each) and report your autograder scores.

| Submission (up to 3, one run each) | Repair | Impact | Passed? | Cost | What you changed before it |
| ---------------------------------- | ------ | ------ | ------- | ---- | -------------------------- |
| 1                                  | TODO   | TODO   | TODO    | TODO | n/a                        |
| 2                                  | TODO   | TODO   | TODO    | TODO | TODO                       |
| 3                                  | TODO   | TODO   | TODO    | TODO | TODO                       |

**Starter incident versus held-out incident.** Did repair, impact and cost carry over? If not, give your best explanation, accounting for each submission having only one graded run:

> TODO

## Submission

1. `Command (⌘) + F` for `TODO`. No results means you're done. Delete rows you did not need.
2. Push all changes to your remote repository and submit the repository link to the **Assignment 6 (Writeup)** assignment on Gradescope. You can resubmit it as often as you like; your `week6/` folder goes to the separate **Assignment 6 (Autograder)** assignment (up to 3 submissions).

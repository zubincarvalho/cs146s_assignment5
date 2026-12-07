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
| 1   | Isolation only: baseline prompt, Sonnet, high effort; no user plugins/skills/MCP, four tools, no auto-memory, 5-minute cache writes | Smaller prefix and cheaper cache writes | 3 / 3 | 1.00 / 1.00 | $1.37 | As part of the final setup |
| 2   | #1 with medium instead of high effort | About half of baseline output was thinking | 1 / 2 | 0.72 / 1.00 | $0.64 | Not alone |
| 3   | #2 plus two parallel sessions (repair, report), authority ranking, repair/report instructions, evidence parser, removal of `app/AGENTS.md` and `app/CLAUDE.md`, and checks in `run.sh`; Sonnet medium | Smaller contexts, less log parsing, explicit upgrade and compatibility checks | 5 / 5 | 1.00 / 1.00 | $0.48 | **Yes (final)** |
| 4   | #3 with Haiku (high) for the report | Report work is mostly mechanical with the parser | 3 / 3 | 1.00 / 1.00 | $0.38 | No: 277-353 s against 93-133 s |
| 5   | #3 with Haiku (high) for both parts | Haiku's input and output cost 1/20 of Sonnet's | 3 / 3 | 1.00 / 1.00 | $0.17 | No: 507 s, 599 s and one stopped at the 600 s limit |
| 6   | #3 plus a fresh Sonnet-medium review session after the repair (`agent/review.md`), made after graded submission 1 | Submission 1 failed 4 of 17 held-out incident scenarios after a 121 s run; a second session that assumes the fix is incomplete and checks every ticket outcome against every path could catch the missed ones | 2 / 2 | 1.00 / 1.00 | $0.59 | **Yes (submission 2)** |
| 7   | #6 with the review session at high effort | Submission 2 still missed 1 of 17 held-out incident scenarios; more thinking where the gaps are found, without raising the effort of the whole run | 2 / 2 | 1.00 / 1.00 | $0.81 | Not submitted: in one run the reviewer found and fixed a real gap (an old `events` table without the key column), but it costs over the $0.75 full-credit line. I kept submission 2 as the active one and did not use the third attempt |

All arms ran on the starter incident. Arms overlapped in time on one machine, so run times are only indicative. Each ran in its own copy of the workspace with separate ports, without `writeup.md` (it describes the starter incident) or `assignment.md`, and I searched the tool calls of all 16 runs for `tools/starter`, its answer file, the writeup, `assignment.md` and leftover scratch files. The only hits were one #1 run using a `/tmp/scripts` directory that it made itself. The baseline itself is a single run ($1.59), without these controls. Two further #6 runs scored 0.00 on repair and are not counted: my default `node` was Homebrew v23.5.0, which cannot run the api's `.ts` sources, so the api failed to start in every scenario, even on the unchanged app. With Node 24 (as the assignment requires) on `PATH`, both #6 runs passed. The graded runs were not affected.

**The change that fixed the most failing categories**, and why it worked:

> The baseline and #1 passed every category, so there was no baseline failure to fix. The one failure came from my own change (#2): incident 4 of 9 in one of two runs. #3 at the same effort passed 5 of 5.
>
> In that failed run the agent attached the idempotency key only to newly published bus messages. Repeats that the old release had already queued never carried it, so they were not cancelled; the run failed scenarios such as "a repeat the deployed release queued for a retry is not sent once the release is replaced". `repair.md` asks for the state left by the old release (databases, queued rows, outbox messages) to be repaired after an upgrade and tested. That is the plausible reason #3 holds up, but #3 changed several things at once, and 1 of 2 against 5 of 5 is a small sample. I wrote that instruction before the failure, but after reading the ticket, which asks for already-queued deliveries to be cancelled.

**The change that saved the most money**, and why it worked:

> Lower effort. From #1 to #2 only effort changed, and the average fell from $1.37 to $0.64 (53%). It cut thinking and also the length of the session: the two medium runs used about 1.6M cache-read tokens each against 3.5M to 4.6M in the high runs. It was not safe alone (see above). Moving from #2 to #3 saved a further $0.16 (25%) and passed every run.
>
> Isolation and the 5-minute cache cut the first request from 26,193 cache-write tokens at $4.00/M to 5,842 at $2.50/M ($0.106 to $0.016). Average cost per run fell from $1.59 (one run) to $1.37, but #1 ranged from $1.11 to $1.57, so I would not put a precise figure on that saving. Some of it only reflects my machine, since the grader does not load my plugins.

**A change that did not work**, and what it showed you:

> Medium effort on the unchanged baseline prompt (#2). It halved the cost, but one of two runs scored 0.44 on repair while its bundled checks read `3 of 3 scenarios pass` and its own report called the incident fixed. Two lessons: the bundled check is not evidence of a correct repair, and effort can be cut once the prompt supplies the checks the model would otherwise have thought of.
>
> All-Haiku (#5) also did not work in practice, despite 3 of 3 passes and the lowest cost. It produced 163k-175k output tokens per run and used 507 to 600 seconds; the third run was stopped at the limit and passed only because its files were already written. On a graded run that is a gamble, as a slower provider would cut it off.

**Your final setup.** What `run.sh` does, step by step, and which model handles each step:

> `run.sh` uses `claude-sonnet-5-5` at medium effort for every step.
>
> 1. It sets 5-minute cache writes and turns off auto-memory, user settings, MCP servers and skills, leaving Bash, Read, Edit and Write.
> 2. It deletes `app/AGENTS.md` and `app/CLAUDE.md` in the workspace, since they contradict the contracts and would load by themselves.
> 3. It starts two fresh sessions in parallel. Both get `agent/context.md` (ticket and contracts outrank other documents, what not to read) and the ticket. The **repair** session gets `agent/repair.md`; the **report** session gets `agent/report.md` and uses `agent/evidence.py`.
> 4. `agent/evidence.py` only parses the formats in `evidence.md` and counts corrupted rows. It contains no incident logic.
> 5. After the repair session, if fewer than 330 seconds have gone, a fresh **review** session (Sonnet, medium; `REVIEW_EFFORT=high` is experiment #7) gets `agent/review.md`. It reads the diff against a copy of `app/services` taken at the start, lists each outcome the ticket asks for against each path that can reach it (restarts, crash points, already-queued state, old bus versions, resend, re-enable), writes scenarios for uncovered lines, and fixes gaps. This step was added after graded submission 1 (experiment #6).
> 6. Afterwards the script checks that `out/impact.json` is a JSON object and that `bin/evaluate` passes. If either fails and fewer than 420 seconds have gone, it reruns that part with Sonnet at low effort. The fallback was never triggered in the five runs (exactly two sessions each). These checks are weak: they would not have caught the failure in #2.

**Final setup on the starter incident.** Record your results; add rows for repeated runs. Briefly explain any variation you observed.

| Run | Repair | Impact | Cost |
| --- | ------ | ------ | ---- |
| 1   | 1.00   | 1.00   | $0.5398 |
| 2   | 1.00   | 1.00   | $0.5022 |
| 3   | 1.00   | 1.00   | $0.4761 |
| 4   | 1.00   | 1.00   | $0.3786 |
| 5   | 1.00   | 1.00   | $0.5129 |
| 6 (#6, with review) | 1.00 | 1.00 | $0.6369 |
| 7 (#6, with review) | 1.00 | 1.00 | $0.5375 |
| 8 (#7, high-effort review) | 1.00 | 1.00 | $0.8098 |
| 9 (#7, high-effort review) | 1.00 | 1.00 | $0.8064 |

Runs 1 to 5 are setup #3 (submission 1). Average $0.48, range $0.38 to $0.54, 93 to 133 seconds. Runs 4 and 5 used the contents of the submission zip (minus `assignment.md`). With the review step (runs 6 and 7) the average is $0.59 and runs took 151 to 326 s; on the starter incident the reviewer found no gaps either time, wrote extra scenarios (re-enable catch-up, resend, v2 events, a repeat arriving before its event) and changed no code. Scores did not vary; cost did, with the number of requests (25 to 36) and cache reads (0.69M to 1.13M).

**What will transfer?** The held-out task is a different incident in Switchyard. Which parts of your setup are about how to work in this repository and its evidence, and which might only have helped with duplicate events:

> These are predictions: every run was on the starter incident, so nothing here measures transfer.
>
> **Likely to transfer:** ranking `task.md` and `contracts/` above ADRs, READMEs and agent notes; reading evidence through a parser for the formats in `evidence.md` (truncated rows, repeated batches, unsynchronised clocks, cut ids) instead of by eye; joining several logs, because no single file is complete; and writing scenarios that cover restarts, already-queued work and old bus versions.
>
> **Specific to this incident:** looking keys up in stored events, the `event.repeated` message, cancelling repeats, and grouping by merchant and idempotency key. I kept it out of the prompts and the parser. Two risks remain. The repair prompt's emphasis on old queued state came partly from this ticket, and may be wasted effort elsewhere. The parser's row count was checked only against this incident's evidence, so a format it has not met could be miscounted.

## Part III: Graded Submissions

Upload a zip of your `week6/` folder to the **Assignment 6 (Autograder)** assignment on Gradescope (up to 3 submissions, one run each) and report your autograder scores.

| Submission (up to 3, one run each) | Repair | Impact | Passed? | Cost | What you changed before it |
| ---------------------------------- | ------ | ------ | ------- | ---- | -------------------------- |
| 1                                  | 0.76   | 1.00   | No      | $0.4435 | n/a (final setup, #3)   |
| 2                                  | 0.94   | 1.00   | No      | $0.5978 | Added a fresh review session after the repair (#6) |

**Starter incident versus held-out incident.** Did repair, impact and cost carry over? If not, give your best explanation, accounting for each submission having only one graded run:

> **Impact carried over; repair did not fully.** Impact was 1.00 on both graded runs, as on every starter run. Regressions (51 of 51) and compat (8 of 8) also carried over. The gap was in incident scenarios: 13 of 17 in submission 1, 16 of 17 in submission 2, against 9 of 9 on every starter run.
>
> - **Why the report transferred:** it is close to mechanical once the evidence is parsed. `agent/evidence.py` handles the formats in `evidence.md`, not this incident, and `report.md` gives a general method (union of files, key on ids, one clock per file). The held-out ticket evidently fit it.
> - **Why the repair did not:** the held-out incident has nearly twice as many incident scenarios (17 against 9), so more paths to the same wrong outcome. In submission 1 the repair session declared itself done after 121 s, having passed `bin/evaluate` and its own scenarios. This is the failure I saw in experiment #2: the bundled checks and a self-written test set do not show that every path is covered. Starter runs never showed it because the starter has fewer paths, and the repair prompt's emphasis on old queued state was partly shaped by the starter ticket.
> - **What the review step did:** submission 2 added a fresh session that assumes the fix is incomplete and checks each ticket outcome against each path. Incident scenarios rose from 13 to 16 of 17. With one graded run each, I cannot separate the effect of the review from run-to-run variance; experiment #2 showed that the same setup can swing between 0.44 and 1.00 on repair. The review direction is supported by experiment #7, where a high-effort reviewer found a real upgrade gap in practice.
> - **Cost carried over:** $0.44 and $0.60 graded, against $0.48 and $0.59 averages for the same setups on the starter. Cost depends mostly on the setup's shape (sessions, effort), not on the incident.
>
> **What I would do next:** spend the remaining headroom on the review (high effort, #7, about $0.81) or a second medium review round, and check for a fix that passes `evaluate` but leaves a path untested. I stopped at submission 2 to keep full cost credit, and because one more single graded run would not tell me whether the change or the variance had helped.

## Submission

1. `Command (⌘) + F` for `TODO`. No results means you're done. Delete rows you did not need.
2. Push all changes to your remote repository and submit the repository link to the **Assignment 6 (Writeup)** assignment on Gradescope. You can resubmit it as often as you like; your `week6/` folder goes to the separate **Assignment 6 (Autograder)** assignment (up to 3 submissions).

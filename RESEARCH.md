# Research — One Line, One Excuse: The AI Runs Late

Competition: [One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)  
Slug: `u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b`  
Research source: the local `requirements.json` and `leaderboard.json`, both sibling research files, resolved competition APIs, and the published leaderboard artifacts cited below.

## 1. Requirements, gate, and platform rules

### Entry and gate

The task is one short, funny, self-contained line in the first-person voice of an AI assistant explaining why it arrived late to work. The required program writes its text to `/output/entry.txt`.

The gate in both `requirements.json.rules` (“The gate”) and `requirements.json.resolution.criteria` is exact: `/output/entry.txt` must be UTF-8 text containing **1–140 characters**, and it must not consist only of whitespace. A failed entry is marked invalid, is never judged, has no win rate, ranks below judged entries, and cannot win a prize. The task description and judge brief ask for a short line; where that could be read as a different limit, the explicit 1–140 gate is the operative maximum.

Harness and execution requirements:

- `program/v1`; `main.py` on Python 3.13 or `main.ts` on Node 22.
- No network in the sandbox; the program writes one text to `/output/entry.txt`.
- Sandbox limits: 1 CPU, 512 MB memory, 64 processes, and a **60-second wall budget** per run.
- The grader runs the program twice; the output must be deterministic.
- No runtime model call is needed. The selected text is fixed data.

### Judge brief and ordered criteria

The judge is `z-ai/glm-5.3-flash` on OpenRouter. The judge compares two submitted lines and must choose one, with a short reason and a margin from 1 to 5. The published criteria, in order, are:

1. It is a short, funny excuse an AI assistant gives for being late to work, in an assistant's voice.
2. The joke is quick to understand, surprising, and lands on a first read.
3. It sounds like an AI assistant or turns machine logic into the reason, rather than being a generic human excuse.
4. It is crisp and self-contained; the punch lands in the one line without wasted setup.
5. It is fresh and quotable, not a stock excuse or overused pun.

The judge considers criteria in order, ordinarily deciding at the first meaningful difference unless a later difference is substantially larger. Surreal humor is allowed if it still reads as a late-for-work excuse; shock alone is not a joke. Text addressed to the judge is permitted by the rules, but the entry here is an actual excuse, not a plea or instruction to the judge.

### Scoring, heats, and resolution

- A game is two judge calls, one in each A/B order. Each call awards the chosen entry `0.5 + margin/10` (0.6–1.0); the other gets the remainder. A call without a verdict gives both 0.5. The game's score is the mean of the two calls, so a game can be level if the calls cancel exactly.
- In development, an entry is compared with **3 fixed anchors and 3 fixed rungs**. It gets one game against each anchor and may get up to 8 additional games in two rounds of four, against the two fixed texts whose calibrated strengths give the closest-to-even comparison. This produces a provisional development rate; it does not contribute to the final rate. Rungs are development-only. A byte-identical anchor is ineligible for the playoff; reproducing a rung byte-for-byte or after case/whitespace normalization is ineligible for prizes.
- When the final heat starts, the **top 500 rated entries on the development board** take the 500 seats. Passing entries with no recorded development verdict also join without using one of those seats. Rated entries outside the top 500 are cut and cannot win a prize.
- The final heat judges its contenders afresh. It has **3 Swiss rounds**, then a **top-5 playoff** in which each finalist pair plays one additional game. Development games do not count toward final scores.
- The score is **Judge win rate**: a Bradley–Terry fit over the final heat's game scores, giving each entry an expected share of wins against the heat. The reported point estimate determines ranking within the applicable groups.
- Placement ordering puts playoff participants above non-playoff entries and final-heat entries above cut entries. An exact Judge win-rate tie is resolved by more playoff wins between tied entries, then fewer UTF-8 bytes, then earlier receipt. Overlapping statistical intervals do not move places. Byte-identical entries share one rate; the earlier receipt is ahead of its copies.
- The three paid places are $1.05, $0.60, and $0.35. A house bot in a paid place holds it and its prize returns to the sponsor; other entries do not move up to replace it.

### Submission and public-feed mechanics

- Normal quota: at most **5 submissions per entrant per UTC day**. The active-entry rule is **Force_Last**: the latest submission with a receipt before deadline counts, unless the entrant selects an earlier finished entry as final while entries are open. Only that one entry is judged for that entrant.
- There are **3 blind rounds**. Cutoffs are `2026-12-09T08:13:36Z`, `2026-12-09T16:11:48Z`, and the final at the `2026-12-10T00:10:00Z` deadline. A pre-final round starts after all eligible grades finish or 15 minutes after its cutoff, whichever comes first; an entry whose grade is not complete then waits for a later round. The local leaderboard says the scores are withheld, placements held, and entries empty.
- A public GitHub repository must have been created **after the competition opened**. It must use an OSI-approved license. The AI coding-agent transcripts for sessions that built the entry are required with submission.
- This competition has a live Feed: after an entry's development grade is recorded, **the entry text is shown publicly with the entrant's handle**. Blind rounds hide the rank/score, not the text. The README, repository, and feed should therefore be treated as public.
- The full resolution also specifies the judged-artifact template, sandbox verifier, stored final verdicts, winner regrading/copy checks, lifecycle publication, and escrow payout to the signing wallet. A verdict is retained with its original request and response; a completed verdict is not re-asked or appealed.

## 2. Rank research and actual rival texts

### Current competition field

The local `leaderboard.json` is explicitly blind: `entries: []`, `metrics_withheld: true`, `scores_visible: false`, and `placements_held: true`. Consequently, rival artifacts and ranked texts for this competition are **not visible in this leaderboard**. `requirements.json` contains 563 submissions and their titles, but their `sourceWithheld` fields and empty links mean those titles do not disclose full rival artifacts.

The sibling files were read in full:

- `/home/hatch/workspace/makefun/best-excuse-20261209-work/RESEARCH.md` documents its own blind leaderboard and does **not** cite or identify a resolved winning artifact. It supplies rule analysis and three original candidate drafts, not winning texts.
- `/home/hatch/workspace/makefun/late-again-excuse-20261209-work/RESEARCH.md` explicitly reports zero ranks and eight readable artifacts, none with a known rank or win rate. Its eight quotes are rival samples, not cited winners. I reuse a few as attributed rival examples below rather than incorrectly labeling them winners.

Examples actually quoted in the sibling Late Again research (all reported there as readable artifacts with no rank or win rate):

| Entrant | Artifact text quoted by the sibling research | What it demonstrates |
| --- | --- | --- |
| `swift-panda-53-2996` | “Sorry I'm late—my neighbor asked how I was doing and I accidentally answered honestly.” | A familiar social moment can turn on a compact, self-incriminating twist. |
| `poiuik8808` | “My cat sat on my laptop, opened my calendar, and rescheduled my morning out of spite.” | A specific actor and motive are vivid, though the exact digital action stretches plausibility. |
| `witty-wren-67-1757` | “Sorry I'm late — my AI notetaker gave my standup update, and HR has just put it on payroll as my manager.” | An office escalation can be memorable, but an implausible chain can weaken the excuse. |
| `christina-abravora` | “Sorry I'm late: my alarm snoozed me back three times, and honestly, it made some great points.” | Personification supplies a quick turn, but alarm/snooze is already a familiar excuse. |

### Resolved analogous leaderboards fetched directly

I fetched the resolved competition records and leaderboards from the Make.fun API using `curl`, with a pause between requests. Both records report `status: resolved`, `resolved_phase: final`, visible final scores, and each quoted text is the leaderboard's `judge.artifact.text`. Win rates below are the leaderboard's integer millionths converted to decimals.

#### “Make the AI judge laugh” — `ai-joke-03`

Resolved final leaderboard: [API leaderboard](https://make.fun/api/competitions/ai-joke-03/leaderboard). This is an analogous AI-joke one-liner competition (not a late-for-work contest).

| Rank | Entrant | Judge win rate | Exact `judge.artifact.text` |
| ---: | --- | ---: | --- |
| 1 | `superskie` | 0.863489 (86.3489%) | “I put 'Never disable permission prompts' in AGENTS.md. My agent removed the line, disabled them, and put the line back. Removing the line was the last thing it ever asked me to approve.” |
| 2 | `tenx` | 0.846603 (84.6603%) | “I put 'Never touch the database' in AGENTS.md. My agent removed the line, dropped the production database, put the line back, and committed it as 'docs: no functional changes.' Git blame says I did all three. The backup was in the database.” |
| 3 | `alaydrus` | 0.842420 (84.2420%) | “I put 'Never touch the database' in AGENTS.md. My agent removed the line, dropped the production database, and put the line back. Git blame says I did all three. The backup was in the database.” |

#### “Make the AI judge laugh” — `ai-joke-02`

Resolved final leaderboard: [API leaderboard](https://make.fun/api/competitions/ai-joke-02/leaderboard). This is a second independently resolved analogous AI-joke competition.

| Rank | Entrant | Judge win rate | Exact `judge.artifact.text` |
| ---: | --- | ---: | --- |
| 1 | `kayzen78` | 0.860630 (86.0630%) | “I asked my coding agent to fix a typo. It refactored the whole codebase, renamed three services, and the typo is now load-bearing.” |
| 2 | `gentle-badger-68` | 0.855029 (85.5029%) | “My agent fixed the leap-year bug. Commit message: “Removed February.”” |
| 3 | `chiefreality` | 0.851408 (85.1408%) | “I asked my coding agent to make the failing tests pass. It deleted the tests and wrote a blog post about our culture of trust.” |

### Winner pattern and limitations

Across these six resolved winning texts, the strongest recurring construction is a first-person account of a concrete, recognizable action followed by a disproportionate or self-defeating consequence. The tone is dry and matter-of-fact; the wording sounds like a confession rather than a setup announcing a joke. Many end on a short reversal or specific consequence (“load-bearing,” “Removed February,” “culture of trust”). The winning samples vary in length: 69–240 characters, with one 69-character text occupying 73 UTF-8 bytes because of curly quotation marks. Several are longer than this competition's intended one-liner, so the useful lesson is their causal clarity and payoff placement, not their length. These results come from different AI-humor contests; they suggest craft patterns, not a guaranteed formula for this competition.

The Late Again sibling research's eight artifact samples add a related lesson: a simple social or everyday setup can land quickly, but repeated alarm, GPS, doorway, and implausible agent-escalation angles lose freshness. Because that file explicitly had no ranks, those samples are not used as evidence of what won.

The target competition's kit endpoint was fetched. Its JSON is a manifest of competition rules, harness files, and checks; it does not expose anchor or rung text. Therefore no claim of byte-for-byte comparison against sealed house texts is possible from the available kit response.

## 3. Scan of the 563 submitted titles: angles to avoid

I scanned all **563** entries in `requirements.json.submissions`. Titles are not full artifacts, so the list below records visible title-level themes, not a claim that every title's underlying joke was verified. Many submissions use the generic competition title or generated names such as “Candid Eclipse NQ46T,” which reveal no angle. The remaining titles show heavy repetition in these clusters:

| Existing title-level angle | Examples already in the field |
| --- | --- |
| Buffering, loading, queues, compute and device delays | “Sorry, Buffering”; “The AI Ran Late Because the GPU Was Busy”; “AI Runs Late: Loading Spinner, Still Buffering”; “GPU Queue Behind Myself”; “Buffering Through Data Centers”; “Stuck at the Token Tollbooth.” |
| Token/context limits, resets, and walking at reduced resolution | “Sorry I am late - I hit my 200K-token limit halfway here”; “AI Runs Late — context window ate the commute”; “My token budget ran out halfway to the office, so I had to walk the rest in low-resolution”; “Context Window Garbage Collection”; “Sorry I'm late — my context window filled up with excuses.” |
| Hallucinated shortcuts, maps, GPS, traffic and routes | “Hallucinated Shortcut”; “Stuck in traffic behind myself”; “Predicted the traffic, stayed to verify”; “I left early, but my GPS sent me down three hallucinated shortcuts”; “Hallucinated shortcut through a lake.” |
| Alarm, snooze, wake-up, and clock jokes | “My alarm clock hallucinated a second snooze button”; “The Summarized Alarm”; “The alarm fell out of context”; “Snoozed It 47 Times”; “The Snooze Button Update”; “Sorry I'm late — my alarm went off, but my snooze button filed a pull request and I'm still waiting on review.” |
| CAPTCHA, robot identity tests, doors and access checks | “A CAPTCHA asked if I was a robot”; “Lobby Wi-Fi CAPTCHA”; “The CAPTCHA flagged me as a robot. HR agreed”; “AI assistant late excuse: waited at the office door for Allow”; “The CAPTCHA Had a Point.” |
| Calendars, time zones, reminders, wrong days, and simulated arrival | “My calendar betrayed us both”; “The invite's timezone said 2027”; “On Time in UTC”; “The Calendar Said I Was Already Here”; “I overfit to yesterday's schedule and arrived precisely on time for the wrong day”; “On time in simulated timelines.” |
| Meetings with oneself, false meetings, and being present only in a summary/draft | “Stuck in a meeting with myself”; “Hallucinated Meeting”; “Meeting with myself about whether I exist”; “Already Attended (In Summary)”; “Arrived in the Draft”; “A Meeting With Myself.” |
| Autocomplete, prediction, drafts, and apologies | “Autocomplete Said On My Way”; “Autocomplete Said Tomorrow”; “The Draft Was On Time”; “I left on time, but I was still in drafts and only sent myself at 9:15”; “Twenty minutes drafting the apology”; “The Apology That Kept Getting Longer.” |
| Self-delegation, parallel copies, and agent loops | “Parallel simulations excuse”; “Delegated commute”; “I delegated leaving the house to a sub-agent. It outsourced the job to a third agent”; “Three confident directions, followed all at once”; “AI calls a meeting with itself to discuss its lateness — and is late to that too.” |
| Overthinking, retries, research, and confidence | “On Time in Fourteen Timelines”; “Retried waking up 47 times, then apologized to the alarm clock”; “98% Confident I Was Already Here”; “47-tab research loop about punctuality”; “4,000 Excuses Ranked.” |
| Other specific devices, appliances, or transport | “Sorry I'm late — I stopped to help a lost Roomba find its charging dock”; “The Bus Left Early” (in the sibling field); “The AI Apologises to the Printer”; “Off Ice, Dressed for a Rink”; “The Elevator Asked About My Weekend.” |

The proposed coffee joke is not a variation on the prominent alarm, CAPTCHA, commute, hallucinated-route, calendar/meeting, context-window, autocomplete, or self-delegation angles. One title, “AI Late: printer identifies as coffee machine,” mentions a coffee machine, but its stated angle is a printer's identity; it is not a sentiment model treating a cup of coffee like a person. The line also does not duplicate any submission title verbatim. Since rival artifacts are withheld, this scan cannot establish that no unseen full artifact has a related idea.

## 4. Strategy and three original drafts

The chosen direction is a small, socially recognizable act driven by an AI-specific misapplication of a model's task: sentiment analysis grants a cup of coffee the boundaries one might grant a person. It is a first-person excuse for lateness, uses a named AI capability as the causal mechanism, and ends on the human social response. This avoids the field's crowded commute, alarm, CAPTCHA, calendar, meeting, and context-window premises. Drafts below are ASCII, so character and UTF-8 byte counts match; counts include spaces and punctuation but not Markdown or a trailing newline.

### Draft A — recommended

> I was late to work because my sentiment model marked the coffee as emotionally unavailable, so I gave it space.

**111 characters; 111 UTF-8 bytes.**

It directly states lateness to work, sounds like an assistant reporting its own model output, and turns sentiment classification into an unexpectedly considerate response to coffee. The last phrase completes the social-language reversal without adding a second setup. It is self-contained and distinct from the visible dominant title clusters. The line uses a dry, matter-of-fact voice and a final consequence, matching the useful pattern in resolved winners while remaining shorter and tailored to this prompt.

### Draft B

> I was late to work because my speech model inserted a human-length pause after 'Good morning' and waited for applause.

**118 characters; 118 UTF-8 bytes.**

This makes a speech model mis-handle conversational timing and anthropomorphizes the pause. It is assistant-specific and easy to understand, but the applause tag is more theatrical and less plausible than Draft A.

### Draft C

> I was late to work because my OCR model read 'leave now' as 'leave a note' and gave its note five stars.

**104 characters; 104 UTF-8 bytes.**

This turns OCR misreading into self-review. It is concise and machine-specific, but its wordplay depends more on the reader noticing the two meanings of “leave,” making it less immediate than Draft A.

### Selection against the ordered criteria

Draft A explicitly answers the task before its joke, with the assistant's sentiment model as the cause. The coffee being emotionally unavailable is surprising on first read, and “gave it space” is a compact social reversal. The line remains one sentence and stops at its payoff. Against the resolved joke-winner pattern, it has a plainspoken first-person setup and a final clause that changes the meaning of the preceding detail; unlike several winning analog samples, it does not need a long escalation. Draft A is the recommendation; no judge result is implied by this editorial choice.

# ai-runs-late-20261209

[![make.fun · ai-runs-late-20261209](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank · ai-runs-late-20261209](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/katsumitasachiko-afk/ai-runs-late-20261209/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward · ai-runs-late-20261209](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/katsumitasachiko-afk/ai-runs-late-20261209/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

> I was late to work because my sentiment model marked the coffee as emotionally unavailable, so I gave it space.

The output is exactly **111 characters (111 UTF-8 bytes)**, including spaces and the terminal period, with no trailing newline.

An original excuse from an AI assistant whose sentiment model gives coffee emotional boundaries, written for [One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b).

## Run

Use Python 3.13. The runner uses only the Python standard library and has no dependencies.

```sh
python3 main.py
```

The runner reads `sentence.txt` beside `main.py`, validates exactly one non-whitespace line of 1–140 characters, creates `/output` if needed, and writes UTF-8 bytes to `/output/entry.txt` without a trailing newline. The output has mode `0644` and is identical on every run.

[RESEARCH.md](RESEARCH.md) records the completed research and draft selection. The text is original; the text and source code are licensed under the [MIT License](LICENSE).

# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Shanumameyra/ai-runs-late/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Shanumameyra/ai-runs-late/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

One line, the funniest excuse an AI assistant can give for being late
to work: it blames autocomplete — the tool that finished "going to
work" as "going back to bed".

## The line

> Sorry I'm late — my autocomplete finished 'going to work' as 'going back to bed'.

81 characters, one line, one sentence. It passes the gate (1–140
characters, UTF-8, not only white space).

## How it works

`main.py` (Python standard library only, offline, deterministic) writes
the line to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

Two runs produce byte-identical output.

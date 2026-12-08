# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/funtoons/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/funtoons/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny deterministic program that writes one system-prompt line for AI
coding agents — a fix for the broken verification loop.

## The sentence

> A test that passes before your change proves nothing: make it fail first,
> then make it pass, then run it once more.

115 characters. It targets the failure mode every working engineer
recognises: a "passing" test that never failed cannot prove a fix, and a
single green run can be a flake. The line closes the loop twice — the test
must fail first, so it can detect the bug, and run once more after passing,
so a flaky pass cannot stand in for a fix. Paste it unchanged into a system
prompt or `CLAUDE.md`.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (exactly 115 bytes, no trailing
newline). Standard library only, no network, deterministic: two runs produce
byte-identical output.

## Entry

Built for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
bounty on [make.fun](https://make.fun).

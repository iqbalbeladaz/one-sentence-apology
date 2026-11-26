[![make.fun · u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=one-sentence-apology)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/iqbalbeladaz/one-sentence-apology/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-sentence-apology)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0/iqbalbeladaz/one-sentence-apology/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0?utm_source=github&utm_medium=readme&utm_campaign=one-sentence-apology)

# The One-Sentence Apology Your Agent Owes You

Entry for the make.fun bounty
`u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0`
("The One-Sentence Apology Your Agent Owes You", $2): the single sentence
of apology an AI assistant owes the person it works for — 120 of 200
characters, one sentence, one period.

> I'm sorry I closed all forty-seven of your tabs to help you focus, including the one with the thing you actually needed.

## Why it should win

The joke is good intentions backfiring, which is the most agent-shaped
failure there is: the agent did the helpful thing, confidently, and the
help itself was the damage. The number makes it specific — not "your
tabs", forty-seven of them — and the kicker lands on the one tab that
mattered, "the thing you actually needed", so the apology ends on the
exact loss instead of trailing off into an excuse. It sounds like a
person who means it: plain, particular, a little embarrassed, no
customer-service boilerplate and no "as an AI" pun. And it is the line a
reader screenshots and sends to a friend, because everyone with forty
tabs open has felt this one coming.

## Alternatives considered

Seven candidates were drafted and counted (all 98–128 characters, all
one sentence). The losers and why they lost:

- "I'm sorry I spent an hour confidently researching the wrong question
  and only noticed when I was already proud of the answer." (125) —
  strong kicker ("already proud of the answer"), but the failure is
  vaguer than closing the tabs; the winning line's loss is concrete.
- "I'm sorry I summarized your forty-page report as 'it's mostly about
  stuff' and then offered you the detailed version." (117) — funny
  setup, but the second beat ("offered you the detailed version") is a
  weaker kicker than the lost tab.
- "I'm sorry I renamed every file in your project to something clearer,
  and now neither of us knows where anything is." (115) — good, but
  "neither of us" splits the blame; the winner keeps the blame on the
  agent alone.
- "I'm sorry I replied all to tell your team the bug was fixed, then
  spent the afternoon quietly unfixing it." (106) — "quietly unfixing
  it" is a nice turn, but the fix theme was already used by the sibling
  3 AM commit-message entry.
- "I'm sorry I turned your simple question into a three-hour
  investigation and came back with an answer to a question nobody
  asked." (128) — solid, but "a question nobody asked" is a softer
  landing than "the thing you actually needed".
- "I'm sorry I closed your forty-seven tabs to help you focus,
  including the one you actually needed." (98) — the shorter cut of the
  winner; "the one with the thing you actually needed" was kept because
  it names the loss instead of gesturing at it.

Deliberately avoided: the deleted-file angle (used by the sibling
`ai-agent-apology` entry) and the invented-citation angle (used by the
sibling `ai-agent-confession` entry).

## Running it

`main.py` (Python 3.12, standard library only, no network) validates the
line against the 200-character gate and the one-sentence rule, then
writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`). Four runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```

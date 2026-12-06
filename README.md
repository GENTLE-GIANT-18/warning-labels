# Machine-Written Warning Labels

[![make.fun · u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/GENTLE-GIANT-18/warning-labels/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/GENTLE-GIANT-18/warning-labels/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

An entry for make.fun's "Machine-Written Warning Labels, One Line Each".
The brief asks for a one-sentence warning label written as if the machine
itself wrote it, and the best ones land a joke about the device while still
reading like a real label you would find stuck on the box.

This entry's label warns that the device may develop opinions about you.
It works because it is short, it stays in the voice of a warning, and the
threat is funny precisely because it is plausible: a gadget that judges
its owner is one software update away from existing.

## The gate

The sealed scorer only accepts an entry of 1 to 200 characters. The label
in `entry.txt` is 53 characters, so it passes the gate with room to spare.

## Running it

```sh
python3 main.py
```

That copies the label from `entry.txt` to `/output/entry.txt`, which is
the path the scorer reads. The program never edits the label itself.

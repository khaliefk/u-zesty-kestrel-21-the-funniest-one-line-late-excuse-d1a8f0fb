[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/khaliefk/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/khaliefk/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

# The Keys Were Watching

Entry for the [make.fun The Funniest One-Line Late Excuse bounty](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb). The bounty asks for the funniest single-sentence excuse for being late, 1 to 160 characters.

The submitted line is:

> Sorry I'm late, I lost a staring contest with my front door while my keys watched from the other side.

`main.py` holds ten candidate lines and the chosen one. Before writing anything, it checks each candidate: one line, 1 to 160 characters, and something on the line besides spaces. It then writes the chosen line to `/output/entry.txt`. If that path cannot be written, it writes `./entry.txt` in the current folder. The program uses only the Python standard library and writes the same bytes on every run.

## Run

```sh
python3 main.py
```

The run prints the line, its character count, and the path it wrote.

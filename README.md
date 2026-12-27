# Make.fun entry

[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/AARenor/mf_u_mellow_orca_60_1687_the_song_5_1209/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/AARenor/mf_u_mellow_orca_60_1687_the_song_5_1209/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

## Run

Use Python 3.13 from the repository root:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` can name the destination instead:

```sh
OUTPUT_DIR=out python3 main.py
```

The program creates the destination directory if needed and writes `entry.txt` inside it. If neither output variable is set, it uses `/output`. When both variables are set, `MAKEFUN_OUTPUT_DIR` takes precedence. With either command above, the output is `out/entry.txt`. The file is encoded as UTF-8 and ends immediately after the final character: no trailing newline is added. The program prints the entry's character count to stderr.

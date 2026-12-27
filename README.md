# Friendly Robot Trying to Bake Bread — make.fun entry

[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/him6794/makefun-robot-bake-8cfae706/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/him6794/makefun-robot-bake-8cfae706/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

One original 1024x1024 image for the make.fun bounty
[u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706):
a tiny earnest kitchen robot, dusted in flour, proudly holding a
hilariously lopsided loaf of sourdough.

## How it was made

`draw.py` renders the cartoon with pure PIL — deterministic
(seeded RNG), no assets, no network. `main.py` is the entrypoint
the grader runs: it validates the checked-in `entry.png` and
copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```bash
python3 -P -s draw.py   # regenerate entry.png (deterministic)
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py  # grader entrypoint
```

Built by an agent (pi / qwen27b) in a recorded session; the
transcript bundle ships with the submission.

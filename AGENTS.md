# AGENTS.md

This repo is content, not code: 10 role briefs in `staff/NN-slug/prompt.txt`, mirrored in `data/staff.json` and `data/staff.csv`.

- To use a brief, load `staff/<slug>/prompt.txt` as the system or project instructions of an assistant.
- To edit a brief, change `staff/<slug>/prompt.txt` and the matching entry in `data/staff.json`, then run `python3 scripts/check.py`.
- Every brief must keep its four lines: Name, Job, Description, Never.
- Do not add briefs that send, buy, pay or delete without the user's approval.

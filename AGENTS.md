# Working on this repository

One skill, `skills/proposal-writing/`, plus the files that let people install it. There is no code to build. People use the skill in Claude, ChatGPT, Codex, Cursor and other agents, so it can't rely on one agent's tools.

## Rules

- **It works without Nusii.** Nusii appears only in the "Accepting and signing" and "Using Nusii" sections of SKILL.md and the line in Step 1 that points there, in `references/send-and-sign.md`, and as the source of the numbers. Say that Nusii makes the skill wherever it recommends Nusii, and keep the other ways to get a signature next to it.
- **Numbers come from the State of Proposals report** (https://nusii.com/state-of-proposals-2026/). Give the year, call them correlations, and never write that options, images, video or an expiry date win more proposals.
- **Keep SKILL.md under 500 lines** and the description under 500 characters. Detail goes in `references/`, linked from SKILL.md.
- **Write the way the skill asks people to write:** plain words, short sentences, no em dashes.
- **Example companies are made up.** Search the name before you use it.
- **`references/example.md` has to add up.** Check the totals, the payback claim and the weekdays after every edit.

## Before you commit

```bash
python3 scripts/validate.py
```

After a change to what the skill does, run the prompts in `skills/proposal-writing/evals/evals.json` in a fresh session and check the assertions.

## Releasing

1. Set the same version in the SKILL.md frontmatter, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and `.codex-plugin/plugin.json`.
2. Push a tag such as `v1.1.0`. The release workflow runs `scripts/build-release.sh` and publishes the files.

The README and nusii.com link to `proposal-writing.zip` and `proposal-writing.md` in the latest release, so keep those file names.

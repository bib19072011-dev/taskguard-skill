# TASKGUARD compatibility and installation matrix

Last checked: 2027-01-02.

This page separates **format/location support documented by each platform** from **TASKGUARD behavior actually tested on that platform**. A compatible folder layout does not prove that an agent follows the skill correctly.

| Platform | Documented layout | TASKGUARD package status | Agent-behavior test |
|---|---|---|---|
| Codex CLI | Agent Skill folder; repository skills under `.agents/skills` | Standard `taskguard/SKILL.md` supplied | Not yet independently tested |
| Codex IDE extension | Uses Codex Agent Skills | Standard skill folder supplied | Not yet independently tested |
| ChatGPT desktop | Supports standalone Agent Skills; plugin distribution is also available | Standard skill folder and optional `agents/openai.yaml` metadata supplied | Not yet independently tested |
| Claude Code standalone | `.claude/skills/<name>/SKILL.md` | Copy instructions documented | Not yet smoke-tested in Claude Code |
| Claude Code plugin | Plugin manifest plus `skills/<name>/SKILL.md` | Root manifest and bundled skill supplied | Manifest and file layout checked by CI; CLI validation still needed |
| Claude.ai / Cowork | Plugin upload/distribution | Root plugin package structure supplied | Account-side upload and activation not yet tested |

## Codex

For repository-local use, place the skill at `.agents/skills/taskguard/SKILL.md`. For personal use, place it under `~/.agents/skills/taskguard/SKILL.md`. The project supplies the source folder `taskguard/`; copy that folder to the appropriate location.

Official documentation: [Build skills for ChatGPT and Codex](https://learn.chatgpt.com/docs/build-skills).

## Claude Code

For a standalone skill, use `.claude/skills/taskguard/SKILL.md` in a repository or `~/.claude/skills/taskguard/SKILL.md` for personal use.

For plugin use, this repository's root contains `.claude-plugin/plugin.json` and `skills/taskguard/SKILL.md`. From the repository root, run:

```bash
claude plugin validate .
claude --plugin-dir .
```

You can also install the repository directly from a Claude Code session on versions that support Git-address installation:

```text
/plugin install bib19072011-dev/taskguard-skill
```

The direct Git-address install flow requires Claude Code v2.1.337 or later. The shorter marketplace-based `/plugin install <plugin>@<marketplace>` flow without a confirmation step requires Claude Code v2.1.339 or later. Check the current official installation guide because minimum versions may change.

Official documentation:
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Create a Claude Code plugin](https://code.claude.com/docs/en/plugins/create)
- [Install and manage plugins](https://code.claude.com/docs/en/plugins/install)

## Updating an installation

- For copied skill folders, replace the installed folder or file with the latest repository version, then start a new agent session.
- For a Git clone, run `git pull` in the repository.
- For a Claude Code marketplace plugin, use **Update now** in the Installed tab or `claude plugin update <plugin>@<marketplace>` with its exact registered marketplace. Automatic updates depend on marketplace settings. Run `/reload-plugins` when the session asks you to reload.
- For a plugin being tested locally with `claude --plugin-dir .`, pull/copy the changes and restart the local plugin session.

## Troubleshooting

- Codex does not discover the skill: check the exact `.agents/skills/taskguard/SKILL.md` or `~/.agents/skills/taskguard/SKILL.md` location and start a fresh session.
- Claude plugin manifest error: ensure `.claude-plugin/plugin.json` and `skills/taskguard/SKILL.md` are at the plugin root. Avoid a nested `repo-name/` wrapper inside the uploaded ZIP.
- Claude command missing: run `claude plugin validate .`, inspect the Installed and Errors tabs, run `claude plugin list`, and reload the plugin if required.
- A skill loads but no browser/runtime is available: do not treat this as an installation failure or claim that the app was tested; mark runtime behavior Unable to verify.

## Compatibility limits

- The format and package layout are checked separately from model behavior.
- A successful plugin or skill load does not prove that a coding agent will detect every defect.
- A skill cannot run browser checks if the selected agent has no browser/runtime tool. In that situation it must report the relevant behavior as **Unable to verify**.
- Platform updates can change import paths, discovery behavior, or plugin validation. Recheck the official documentation before changing these instructions.
- No cross-platform benchmark or independent multi-model evaluation is claimed by this repository yet.

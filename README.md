# Groundskeeper

Groundskeeper helps you understand, maintain, and recover your agent
environments across apps, providers, accounts, and machines. It uses existing
controls on the selected surface and reports what it can verify on the
requested target. Use it to understand where agents are running, keep work
moving through app, account, or provider changes, and recover after
disruption.

The current pack has four on-demand skills, 18 procedures, a guarded cleanup
helper, and a deterministic personal Muse exporter. Get the source and full
Grok Bot and Muse ZIPs from [GitHub Releases](https://github.com/chrisrogers37/groundskeeper/releases).

| Entry point | Scope |
| --- | --- |
| `groundskeeper-accounts` | Named-surface identity, quota, authorized account changes and extension login (A1-A4). |
| `groundskeeper-sessions` | Exact native identity, activity, terminal recovery, checkpoints, rename, requested nudges, restart and handoff (S1-S8). |
| `groundskeeper-connections` | Requested Remote Control, extension bridges, and **Remote-host discovery** through existing authorized connections. |
| `groundskeeper-hosts` | Bounded resource/version observations and explicitly selected guarded scratch cleanup (H1-H3). |

Try “How much disk space is left on my build machine?”, “Can I resume the same
Claude session in its original workspace?”, or “Which account is this app
using?” See [installation and managed copies](docs/install.md) and
[observed native support](docs/support.md). To move a working session, copy the
[Claude Desktop handoff prompt](skills/groundskeeper-sessions/references/handoff.md#hand-the-current-directory-to-claude-desktop)
into the conversation that currently owns the work.

Verify the exact target and route before acting. Inspection alone grants no
authority to change state. Cleanup preserves Git and worktree data, including
clean pushed clones, and holds when eligibility is unknown. Apply requires
separate qualification. This is an early public release with
[documented support limits](docs/support.md), running on demand through
existing controls. See [upstream attribution](UPSTREAM.md) and
[confidential security reporting](https://github.com/chrisrogers37/groundskeeper/security/advisories/new).

The near-term focus is named-target checks, exact recovery and handoff, and
managed install inspection. Opt-in recurring observations, reversible
maintenance, and verified rebuilds of disposable environments from portable
inputs are future proposals with their own evidence and authorization
requirements. See the [project mission](https://github.com/chrisrogers37/groundskeeper/blob/main/PROJECT_MISSION.md).

## Grok Bot setup or recovery

Select the intended Bot. Paste and fill in this request using the
[private skill install guide](docs/install.md#grok-bot-private-skill-installation).

> Set up or recover Groundskeeper using these pins.
>
> - Compatible install guide commit `<full-guide-commit>` at
>   https://github.com/chrisrogers37/groundskeeper/blob/<full-guide-commit>/docs/install.md#grok-bot-private-skill-installation
> - Intended payload source commit `<full-payload-commit>` and release tag
>   `<release-tag>` if known.
>
> Use the public release, authorized private access, or verified attachments.
> Reuse verified files and records. Verify all four native skills and their references. Report
> missing access, ownership evidence, or native readback before changing an
> affected record.

Use a branch link to discover the guide. Resolve and verify an immutable guide
revision before following it. If the guide and payload use different commits,
check that the guide covers the selected payload's operation, layout, and
exact fields.

## Maintainer checks

Run from a source checkout. Use Python 3.11 or later and Git. See
[maintainer tooling](docs/install.md#maintainer-tooling).

```sh
python3 scripts/checks.py
python3 scripts/validate_pack.py
```

The tests construct disposable synthetic packs and cleanup candidates, with
sentinels outside the selected trees. Cleanup candidates and test deletions
stay within those fixtures. Ancestor Git protection checks can enumerate
immediate entries in the real home directory when `TMPDIR` is under it.
Native probes can inspect real process metadata.
The validator checks this pack's packaging contract.
Synthetic tabletop scenarios exercise agent decisions. See the
[support record](docs/support.md) for native observations and
[release drafting](https://github.com/chrisrogers37/groundskeeper/blob/main/docs/release.md#draft-a-release-from-ci)
for verified CI artifacts.

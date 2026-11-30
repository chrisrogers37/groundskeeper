# Groundskeeper

Groundskeeper manages agent environments across apps, providers and machines.
Four on-demand skills use existing controls for account and app management,
session recovery and handoff across systems, connection discovery and repair,
and resource inspection on the target machine. Operations depend on the
selected app, target OS and available capabilities.

The 0.2.0 package contains four canonical skills covering 18
procedures, a guarded cleanup helper and a deterministic personal-Muse exporter.
The [support record](docs/support.md) documents the Claude Code and Codex CLI
manager lifecycles, native Claude CLI and Desktop Code invocation, and
read-based skill loading in Codex CLI, Codex app and Cursor. Personal Muse
reported installing the full ZIP in its Linux VM. The downloaded snapshot
matched all 14 release files byte for byte. In Grok Bot, four account-scoped
private skills loaded the staged originals. Fresh Bots selected all four from
ordinary wording. After a desktop restart, all four loaded again and the
downloaded snapshot matched the full 17-file pack. Grok Bot ZIP plugin
installation and cloud-computer replacement remain unverified. The support
record tracks live host operations separately. Disposable four-skill tests cover
Grok native-record updates/removal and Muse custom-directory updates/removal,
including collision refusal and fresh-session discovery.

| Entry point | Scope |
| --- | --- |
| `groundskeeper-accounts` | Named-surface identity, quota, authorized account changes and extension login (A1-A4). |
| `groundskeeper-sessions` | Exact native identity, activity, terminal recovery, checkpoints, rename, requested nudges, restart and handoff (S1-S8). |
| `groundskeeper-connections` | Requested Remote Control, extension bridges, and **Remote-host discovery** through existing authorized connections. |
| `groundskeeper-hosts` | Bounded resource/version observations and explicitly selected guarded scratch cleanup (H1-H3). |

The pack adds no startup hook, service, credential store, session registry or
transport. Inspection alone does not authorize changes. V1 cleanup preserves
everything containing Git or worktree data, including clean pushed clones;
unknown eligibility also preserves the target. Cleanup apply has a separate
acceptance gate and no substitute deletion backend.

See [installation and managed copies](docs/install.md), [native acceptance](docs/support.md)
and [upstream attribution](UPSTREAM.md). The package is intended for private distribution.
Maintainers can [draft a release from verified CI artifacts](https://github.com/chrisrogers37/groundskeeper/blob/main/docs/release.md#draft-a-release-from-ci).

To install or recover Groundskeeper in Grok Bot, give the selected Bot the
[private skill install guide](docs/install.md#grok-bot-private-skill-installation)
and the full source commit. Include the release tag if known. Paste and fill
in this request:

> Set up or recover Groundskeeper using
> https://github.com/chrisrogers37/groundskeeper/blob/main/docs/install.md#grok-bot-private-skill-installation
> at commit `<full-source-commit>` (tag `<release-tag>` if known). Use existing
> authorized GitHub access or verified attachments, reuse verified files and
> records, and confirm all
> four native skills and their references. Stop and tell me what is missing
> if access or ownership cannot be verified.

Maintainer checks require Python 3.11 or later and use the standard library.
Packaging tests also use Git. The [install guide](docs/install.md#maintainer-tooling)
records tooling environments separately from target operation evidence.

```sh
python3 scripts/checks.py
python3 scripts/validate_pack.py
```

The tests construct disposable synthetic packs and cleanup trees, with outside
sentinels. No test enumerates or deletes real home data. The validator checks
this project's packaging contract, not complete host schemas. Agent scenarios are synthetic tabletop cases; native operations and
host acceptance are recorded separately.

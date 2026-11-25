# Installation and managed copies

The 0.1.0 foundation is not an installable complete skill pack yet. There is one
canonical `skills/` tree, with Claude, Codex and Cursor-format native metadata.
No remote repository has been selected. All mini-ops installation, discovery and
operation cells remain unverified in [the support record](support.md).

Use the selected host's existing native discovery and manager. Current commands,
scope, duplicate-source precedence and removal behavior must be established for
that exact surface before installation. An upstream installation is not evidence
that Mini Ops is installed. Do not add hooks, a sync tool or a second source tree
to make discovery pass.

| Surface | Scope | Install | Update | Verify revision | Native removal |
| --- | --- | --- | --- | --- | --- |
| Claude Code CLI | Native plugin-directory invocation is session-local; persistent local-marketplace user/project scope for this pack is unverified. | Plugin-directory and local-marketplace routes were observed in native help. Exact current invocation and Mini Ops acceptance remain unverified. | Use the selected native manager's supported update route; exact local-catalog refresh behavior unknown. | Record exact loaded source commit and installed bundled-reference hash. | Exact native command and scope for this pack unknown; establish with current manager help. |
| Claude Desktop Code | Selected Desktop Code session; sharing with CLI plugin scope is unverified. | Use its native plugin controls if exposed; this pack's route unknown. | Native update route unknown. | Inspect that session's actual source/revision and read the reference there. | Native removal route unknown. |
| Codex CLI / Codex app | Native manager supports plugin sources; exact user/project scope for each selected surface is unverified. | `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json` are local metadata. Exact current manager install route and acceptance are unverified. | Use native manager update when established; local-source refresh semantics unknown. | Qualify CLI and app separately using exact source commit and installed file hash. | Current native removal route and scope unknown. |
| Cursor | Native plugin installation; user/project scope for this pack unknown. | Use `.cursor-plugin/plugin.json` through the native plugin route; hookless acceptance unverified. | Native update route and duplicate-source precedence unknown. | Compare loaded source/revision and installed reference hash. | Current native removal route unknown. |
| Grok Bot | Inspected upload publishes to a team service; team/install/bot scope and visibility must be explicitly authorized. | Cursor-format ZIP route described below; no upload or installation performed. | Native package replacement/update behavior unknown. | Record release commit, archive hash, selected bot installation and readback hash. | Native team package and bot removal behavior unknown. |
| Muse personal app | Custom skills inside Muse's own runtime, not the Mac; personal/project scope beyond that observed root is unknown. | Derived export followed by separately verified byte-preserving native delivery; route unverified. | Prior-receipt collision rules below; native update transport unknown. | Delivery receipt plus complete output hashes; tested metadata has no version field. | Native removal route unknown; existing probe retirement is separately authorized. |
| Muse Code | Not a v1 target. | Unknown; no manifest is shipped. | Unknown. | Unknown. | Unknown. |

## Revision evidence

Every distributed change synchronizes native manifest and catalog versions.
Record the exact clean source commit and the installed source. Read a named
existing bundled reference from the actual installed pack, normally
`skills/mini-host/references/cleanup.md`, and compare its hash to that file in the
source commit. A version label alone can match a stale draft. Matching a file
hash establishes only the file read. Record named discovery, ordinary-wording
discovery, invocation, file resolution and actual operation independently.

The packaging validator runs read-only, rejects links even when they point inside
the pack, and checks simple single-line frontmatter. It is not an installer or a
claim to implement complete host schemas.

## Grok Bot archive

After a complete release is pinned, use existing `git archive` with exactly these
paths; no new packager or `docs` glob is needed:

```sh
git archive --format=zip --output=/absolute/output/mini-ops.zip <release-commit> \
  .cursor-plugin skills README.md LICENSE UPSTREAM.md docs/install.md docs/support.md
```

Record the release commit and archive SHA-256, inspect the listing against that
allowlist, and reject every symlink. The two documentation files preserve the
README's installation/support links. Package upload is team publication: it
requires authorization naming scope and visibility. Qualification permission
alone does not authorize uploading. Without that authorization, leave the pack
not installed. Package upload is separate from private skill-content import.

## Personal Muse derived copy

The observed-compatible destination is `~/workspace/custom-skills/` **inside
Muse's runtime**. It is not a Mac installation path. The future bounded local
export derives `mini_accounts`, `mini_sessions`, `mini_connections` and `mini_host`
from one clean source revision. It is not an installer, transporter or registry.
The tested metadata carries name, title, description, category and
`include_in_prompt: false`; it has no version field.

Delivery requires an independently verified native route that preserves bytes
and reads every file back. If that route is unavailable, report not delivered;
partial or unknown receipts remain partial or unknown. Inspect destination
collisions first. An update can replace only a prior output whose complete file
set and hashes match this pack's earlier delivery receipt. Changed, extra,
foreign or unverifiable files stop the update. Never overwrite by name alone or
ask Muse to rewrite production bodies. Keep the existing synthetic probe until
its retirement is separately authorized.

Skill loading in Muse's Linux runtime does not establish Mac Mini access. The
observed native Mac connection has no shell/program runner; terminal recovery,
restart and guarded cleanup are unavailable through that connection. Installing
a transport or enrolling a host is separate work.

## Qualification boundary

Use the actual installed mini-ops skill for a harmless, authorized observation
and a reference read/hash comparison. Record the execution host and surface.
Named invocation and ordinary wording are separate tests. Cleanup readiness also
requires non-deleting real probes against disposable test data and a test-owned
same-user process outside the helper's process tree. Do not change accounts,
restart live sessions, send nudges or delete real data as acceptance probes.

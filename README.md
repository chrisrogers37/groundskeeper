# Mini Ops

Four on-demand skills for native account, session, connection and Mac Mini host
assistance. Mini Ops follows the selected application's existing controls and
keeps account identity, session continuity, connection state and actual host
access as separate results.

This is an incomplete 0.1.0 foundation. The canonical skills and guarded cleanup
helper are not yet authored. Packaging checks do not establish installation or
native support; every surface begins unverified in the [support record](docs/support.md).

| Entry point | Scope |
| --- | --- |
| `mini-accounts` | Named-surface identity, quota, authorized account changes and extension login (A1-A4). |
| `mini-sessions` | Exact native identity, activity, terminal recovery, checkpoints, rename, requested nudges, restart and handoff (S1-S8). |
| `mini-connections` | Requested Remote Control, extension bridges and existing authorized remote-host access (C1-C3). |
| `mini-host` | Bounded resource/version observations and explicitly selected guarded scratch cleanup (H1-H3). |

The pack adds no startup hook, service, credential store, session registry or
transport. Inspection alone does not authorize changes. V1 cleanup preserves
everything containing Git or worktree data, including clean pushed clones;
unknown eligibility also preserves the target. Cleanup apply has a separate
acceptance gate and no substitute deletion backend.

See [installation and managed copies](docs/install.md), [native acceptance](docs/support.md)
and [upstream attribution](UPSTREAM.md). No remote repository or public package
has been selected or published.

Development requires Python 3.11 or later and only the standard library:

```sh
python3 -m unittest discover -s tests -p 'test_packaging.py'
python3 scripts/validate_pack.py
```

The tests construct disposable synthetic packs. Until the four production skills
exist, validation of this checkout intentionally reports missing skill files.
The validator checks this project's packaging contract, not complete host
schemas. Agent scenarios are synthetic tabletop cases; native operations and
host acceptance are recorded separately.

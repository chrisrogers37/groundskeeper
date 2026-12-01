# Groundskeeper mission

Help people understand, maintain, and recover their agent environments across
apps, providers, accounts, and machines.

- Understand where agents are running, which identities and resources they
  use, and which observations the operator can verify.
- Continue work through an app, account, or provider change with the
  available history and a verified route.
- Recover the environment after loss or disruption so work can resume with
  known state and explicit gaps.

Groundskeeper works through agents that already have the authority and
capability to act. Native systems own identity, credentials, session state,
and operation receipts. Verify the exact target and route, report the source
and time of each observation, and carry unknown outcomes forward until they
can be reconciled. Preserve work and prefer reversible steps.

Today the pack provides four on-demand skills and 18 procedures for accounts,
sessions, connections, and hosts. The current focus is named-target checks,
exact native recovery, handoff with provenance, and inspection of managed
copies. The guarded cleanup helper requires its own target qualification.
See [the support record](docs/support.md).

Future proposals include opt-in recurring observations, reversible
maintenance, and rebuilding disposable environments from portable inputs
with verified results. Each would use existing authority and native controls
and require its own authorization, evidence, and recovery design.

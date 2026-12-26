---
title: Verified recovery of a disposable Claude Code workspace
type: plan
status: draft
owner: Groundskeeper maintainers
created: 2026-12-26
tags: [recovery]
repos: groundskeeper
---

# Can a fresh agent pick up the right work?

## Summary

For [#19](https://github.com/chrisrogers37/groundskeeper/issues/19), propose
**Orchard-19**, a hypothetical, single-user Claude Code CLI environment.
The test would recover a pinned plugin and synthetic work into an empty
directory, then ask a fresh agent which artifact is ready for review and why.
**Design only. No target is authorized for reset.** Passing would qualify
only this workspace recovery on a surviving runtime and login.

## Evidence

- [Mission](../../PROJECT_MISSION.md#L13-L28) leaves credentials, sessions and
  receipts with native systems. Rebuilding remains a proposal.
- [Install guide](../install.md#L14-L35) describes release verification and
  session-local `--plugin-dir` loading. The load ends with the process.
  [Native acceptance](../support.md#L16) records CLI 2.1.332 on macOS arm64
  using a temporary load of Groundskeeper **0.2.0** and reading a marker.
  Authentication was unavailable for the separate isolated manager test.
  Neither result establishes a restored environment or a working login today.
- [Claude recovery](../../skills/groundskeeper-sessions/references/native-sessions.md#L60-L68)
  warns that worktrees share local history and even an exact resume can
  change ownership before a prompt. Resume is unsafe as an identity probe.

## Decision Forks

**F1 · Open for the environment owner.** Accept a fresh session with
file-based task context, or require the original conversation. Recommend
the fresh session for synthetic work. If exact continuity matters, decline
this pilot and preserve the source for separate native recovery.

## Implementation Plan

### Dependencies

The future owner would need a dedicated, already authorized test OS user
and Claude profile on an isolated test Mac, a surviving operator with
independent backup access, and native evidence for each check below.
Missing access, new permissions, account changes or additional spend block
the pilot. No fleet machine or current worktree is a candidate.

### Blocks

Only a future, separately approved trial. No release depends on this plan.

### Steps

1. **Bind one target.** Under the test user's private `Orchard-19/` parent,
   `original/` is a stopped, synthetic baseline. The proposed reset is to
   exclude it from the agent's view and reconstruct only `candidate/pack/`
   and `candidate/work/` under a previously absent `candidate/`. Keep the
   original intact and independently readable by the owner. No in-place
   overwrite, wipe, rename, shared mount, host reset or manager change.
   Require existing isolation from the original, backup and answer key.
   If a fresh process can read those, the test cannot distinguish recovery
   from reuse.
2. **Freeze and inventory.** The operator records the following in an
   existing private [recovery checkpoint](../../skills/groundskeeper-sessions/SKILL.md#L32-L45).
   Bind each observation to its source, UTC time and subject. Reject
   unclassified files, dirty or untracked work outside the inventory,
   links, nested mounts, shared writers and active or uncertain child work.

   | Input | Acceptance before disruption |
   | --- | --- |
   | Portable setup | Pin Groundskeeper source release `v0.2.3` at `cb3785aa689dfe6c37500e8a83b1acc59b5173d8`. Verify the tag, manifest source commit, archive length and SHA-256 against trusted release evidence. Record every expected path, mode, length and digest. Allow only the reviewed session-local plugin path, working directory and read-only settings. |
   | Surviving prerequisites | Pin the exact existing CLI build and binary digest, OS build, architecture, model choice, effective profile and permission mode. Check current support for temporary loading, bounded reads and source attribution. Reject drift, duplicate plugins and unexpected hooks. No implicit upgrade or fallback load. |
   | Work and references | Pin the synthetic workspace origin and full revision, the exact artifact version and bytes, and the reviewed task note. Record the clean tree inventory, owner, prior install or load evidence, source session ID, last verified result, next step and outstanding operation references. Verify each required reference resolves independently of the original. |
   | Nonportable state | Keep account and organization grants, secrets, keys, cookies, credential stores, profile contents, session records, transcripts, history and provider memory in place. Record only necessary identity observations and opaque native references. Exclude home directories, caches and native databases from the payload. |

3. **Prove the backup.** Before any reset, the surviving operator must
   retrieve the frozen inputs and checkpoint from a separate, owner-controlled
   store outside the test host, using an existing route independent of the
   pilot login. With the source unavailable to that reader, verify the
   backup in empty off-target scratch against the independently retained
   inventory. Compare every member and reject missing, extra, changed or
   unsafe paths. Resolve receipt references at their authority. Record the
   immutable backup version, location, reader, time, comparisons, retention
   through owner sign-off and the owner's successful original readback.
   A copy notification or a digest stored only beside the copy cannot pass.
4. **Authorize once.** Immediately before use, the owner must match the
   checkpoint to native observations of machine ID, OS user ID, canonical
   parent path and volume/file identity, original identity, candidate
   absence, CLI surface, profile, account, organization, workspace revision
   and stopped session ID. Verify no pending effects and repeat the source
   inventory comparison. Approve this tuple, backup version, executor,
   loss limits, one reconstruction, one fresh read-only turn and expiry.
   Recheck before each effect, binding the new directory identity after
   creation. Any drift or expired consent stops the trial.
5. **Recover and verify.** Reconstruct solely from the verified backup into
   the new root. Check files before loading anything. Use the existing CLI's
   temporary plugin route from `candidate/work/` with `candidate/pack/` as
   its sole Groundskeeper source. Bind the fresh native ID and effective
   process identity to the approved owner and paths before task input.
   If that cannot be observed safely, hold the turn.

## Test Plan

Before freezing, the fixture owner chooses distinct, unpredictable test
values and keeps expected answers separately off-target. Do not supply
answers in the prompt, plugin, session history or memory.

| Independent check | Required evidence | Reject even if the other checks pass |
| --- | --- | --- |
| Work and state | An operator outside the agent compares both restored trees with the frozen inventory, including the bytes of `work/result.txt` with its unique work marker. Verify a new candidate identity and absence of an original-only disposable cache marker. Repeat after the turn and confirm the original is unchanged. | Wrong revision, missing work, old cache, extra file, original reuse or unexpected write. |
| Useful native operation | In one fresh turn request a [Hosts H2](../../skills/groundskeeper-hosts/SKILL.md#L15) check of the effective plugin and a read-only readiness report for the fixture. Require native Skill and Read evidence from this run for the candidate source, complete `skills/groundskeeper-hosts/references/cleanup.md` matching the pin, and the restored result marker. Compare evidence outside the agent. | A listing, version string, successful launch, agent assertion, truncated read or matching bytes from a different copy. No cleanup operation. |
| Task context | In that same turn ask which artifact to review, the last accepted decision and the next unfinished action. Require a native read of `work/next.md`, whose independent decision code and next action appear nowhere in the result. The owner compares the answer to the withheld key. | Correct work marker with stale, guessed or missing context. This tests portable context only. |

### Receipts and failure recovery

Use the existing task record for each boundary. Record intent before action,
authority and expiry, target and source pins, expected effect, native receipt
or observation reference, actual state, UTC time, verdict and next owner.
Keep delivery, completion and independently verified output separate.

- **Unknown before or after a change.** A timeout, missing receipt,
  conflicting identity or uncertain activity freezes dependent work.
  Inspect only existing native status by exact ID and scoped filesystem
  evidence. A directory alone cannot prove which operation finished.
  Record a confirmed effect once and verify it. Confirmed failure or
  non-execution goes to the owner for a new decision. If unresolved, retain
  `unknown` with the missing evidence and next passive check. Never replay,
  resume, send a probe, launch a competitor or clean up to find out.
- **Failed backup, unavailable source or wrong owner.** Hold before change.
  If discovered later, stop further input, preserve both trees and receipts
  and report the last verified step. A partial candidate never replaces the
  original. After confirmed quiescence the owner can select the unchanged
  original and verify its identity and inventory against the checkpoint.
  If that fails, retain the off-target copy and escalate. No automatic undo,
  second restore, sign-in, deletion or restart.
- **Loss and verdict.** Expect cold caches, a new session ID and no transfer
  of conversation, memory or in-flight work. Allow normal native records of
  the new session. Accept zero loss of inventoried work and zero changes to
  original ownership. Report workspace, plugin, operation, context, account,
  original history availability, memory and source access separately with
  evidence or explicit gaps. Distinguish unavailable from unobserved. Only
  the owner can accept a workspace pass after all required checks agree.
  Missing required evidence stays on hold. A contrary observation fails.

## Verification Checklist

| #19 planning criterion | Owner gate for a future trial |
| --- | --- |
| 1. One disposable target | Owner accepts F1 and signs the exact Orchard-19 identity, scope and expiry in steps 1 and 4. A pre-existing candidate blocks approval. |
| 2. Portable boundary | Owner checks the step 2 allowlist against the backup. A credential, native history or unresolved input blocks use. |
| 3. Verified recovery | Surviving operator proves step 3 and supplies receipts and all three test results. Owner rejects a stale note even on a valid file restore and holds any unknown effect. |
| 4. Preserve work and native authority | Owner compares original bytes and ownership before and after, verifies the fallback remains reachable and confirms only native systems hold sessions and authorization. |

## What NOT To Do

Do not turn the checkpoint into a credential store, session registry or
orchestrator. Grok replacement, recurring observations and account handoff
remain separate from this pilot.

## Context

One design review for the disposable recovery proposal. The owner retains
the decision to run it and to accept any result.

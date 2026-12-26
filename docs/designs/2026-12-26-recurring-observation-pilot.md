# Did the scratch volume fall below 1 GiB?

**Proposed pilot · [#18](https://github.com/chrisrogers37/groundskeeper/issues/18) · Design only**

Give an operator watching a short build two chances to see whether scratch
space is getting tight. On one disposable macOS test volume, show the space
available to a non-root user five and ten minutes after opt-in. End at minute
15. No alerts or actions follow a low reading.

Groundskeeper still operates on demand. The project owner can keep the
Hosts resource check (H1) manual
or approve a prototype if a second reading during a visible session is useful.
Merging this design grants no permission to build, run or schedule it.

**Success measure.** Given 1,280 MiB then 768 MiB, the operator can identify
the second sample as below the threshold, its source and actual time, and
whether it is still fresh. Require two correct rows from exactly two reads,
zero writes or sends, and all failure cases below to pass. A gap never counts
as a measurement. Two readings cannot establish continuous coverage.

## Evidence

[Mission lines 13–28](https://github.com/chrisrogers37/groundskeeper/blob/2851ae4f49951d2bfa71dca12d0474524bd4f7ae/PROJECT_MISSION.md#L13-L28)
and [#7's scope decision](https://github.com/chrisrogers37/groundskeeper/issues/7#issuecomment-7295695573)
reserve recurring authority for separate review. Reuse the named-volume,
read-only [Hosts H1 contract](../../skills/groundskeeper-hosts/SKILL.md#L8-L28).
[Existing operation evidence](../support.md#L35-L46) covers scoped manual
reads. It provides no scheduler qualification.

### Native scheduling limits

Documentation and source review only, 2026-12-26. No timer was armed.

| Candidate | Verified behavior | Consequence |
| --- | --- | --- |
| macOS Dispatch timer in the foreground process | [Apple timer API](https://developer.apple.com/documentation/dispatch/dispatch_source_set_timer) and [public header](https://github.com/apple-oss-distributions/libdispatch/blob/2361ffb78a76f7ee488cd052eb0bc5c767118bf9/dispatch/source.h#L688-L739) support one-shot and repeating delivery with timing tolerance. [Sleep suspends timers](https://developer.apple.com/library/archive/documentation/General/Conceptual/ConcurrencyProgrammingGuide/GCDWorkQueues/GCDWorkQueues.html). Events can [coalesce](https://github.com/apple-oss-distributions/libdispatch/blob/2361ffb78a76f7ee488cd052eb0bc5c767118bf9/dispatch/source.h#L355-L364). [The implementation counts missed intervals](https://github.com/apple-oss-distributions/libdispatch/blob/2361ffb78a76f7ee488cd052eb0bc5c767118bf9/src/source.c#L536-L557). | Choose two one-shot callbacks with separate slot IDs. Timer delivery proves neither timely execution nor a read. No persistence across process exit. |
| Dispatch cancellation | [Cancellation is asynchronous](https://github.com/apple-oss-distributions/libdispatch/blob/2361ffb78a76f7ee488cd052eb0bc5c767118bf9/dispatch/source.h#L512-L525). [The implementation sets a flag and wakes the source](https://github.com/apple-oss-distributions/libdispatch/blob/2361ffb78a76f7ee488cd052eb0bc5c767118bf9/src/source.c#L1054-L1071). | Close admission and invalidate pending results before canceling. An in-flight call can finish. |
| macOS launchd | [Apple timed jobs](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/ScheduledJobs.html) use job configuration. Local `/usr/share/man/man5/launchd.plist.5`, lines 441–466, distinguishes missed StartInterval firings while asleep or running from StartCalendarInterval wake coalescing. | Exclude background registration and wake catch-up. |
| Claude Code session scheduling | [Native scheduling comparison](https://code.claude.com/docs/en/scheduled-tasks#compare-scheduling-options) describes local prompt runs in an open session, inherited permissions and possible restoration on resume. | Exclude prompt execution, restored tasks and provider data. |

## What the operator approves

> **Off · GK-LAB-01 / GK-SCRATCH-01 · local macOS fixture**
>
> Read available space only, twice, at 14:05 and 14:10 UTC on 2030-01-01.
> Each read must start within the first 30 seconds of its minute.
> Expires at 14:15 UTC. Results stay in this private window until then.
> No notifications, sharing, saved history or automatic action.
>
> **Start now · 14:00 UTC** · **Decline**

The dates and times are illustrative. Show the exact UTC start, both due
times, expiry and the selected fixture instance before confirmation. Require
one affirmative action bound to the entire preview at start.
A stale preview, changed field or missing consent
leaves it off. No advance queue, inherited consent or renewal.

The local controller and target are the same disposable test Mac. Require an
already mounted, isolated, fixed-size scratch filesystem with its own backing
store. The fixture supplies a verified, exclusively held read-only directory
descriptor and expected filesystem identity for this instance. A label or
directory on a shared system volume is insufficient. No mount, path lookup,
enumeration, reconnection or fallback to the operator's disk. If the binding
cannot be guaranteed for the read lifetime, refuse to start.

## What a reading means

Use [fstatfs on that descriptor](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/fstatfs.2.html)
once per admitted slot. Check the returned filesystem identity before using
the [available block count and block size](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/bsd/sys/mount.h#L110-L118).
Compare `f_bavail × f_bsize` with 1,073,741,824 bytes and display whole MiB
rounded down. Equality is at threshold. Zero available blocks is valid.
Missing fields, invalid size or overflow yield unknown. Never infer write
success, which files used space, host health or agent activity.

Example at 14:10:04 UTC. Both reads started one second before they returned.
The header shows 2030-01-01 and GK-LAB-01 / GK-SCRATCH-01.

| Due UTC | Observed UTC | Source | Available | Coverage |
| --- | --- | --- | --- | --- |
| 14:05 | 14:05:01 | local fstatfs | 1,280 MiB · above | historical · 303 s old |
| 14:10 | 14:10:02 | local fstatfs | 768 MiB · below | fresh · 2 s old |

Timestamp the successful return in UTC. Compute age from elapsed time on
each display. A sample is fresh only in the same uninterrupted active period,
under five minutes old and before the next due slot. Once historical, a row
stays historical even after Resume. For a failed attempt show attempt time, no
observation time, unknown value and a fixed reason. For a missed slot show
only due time and reason. If only one read succeeds, show partial coverage and
preserve that row with its age. No substitution, trend or inferred crossing
from incomplete evidence.

## Which reads may run

- Show state, next due time or “none”, expiry, destination, **Pause** and
  **Revoke** in the same view throughout. Off means no callbacks or reads.
  On Start use a fresh in-memory grant and two native wall-time timers.
  Bind each callback to its original grant, generation and slot. The view
  maintains independent deadlines for missed slots, timeout and expiry.
  These cannot trigger reads. Expiry remains armed during pause.
- A timer may queue work. Only the worker can claim a slot, at read start.
  Serialize that decision with control changes and result publication.
  Require the same active grant and generation, visible private view,
  exact binding, unclaimed slot, no outstanding call and time in
  `[due, due + 30 s)`. Check UTC and elapsed time from
  [a clock that includes sleep](https://developer.apple.com/documentation/kernel/1646199-mach_continuous_time)
  against the same windows. Close on clock uncertainty or disagreement over
  eligibility. Expire on the earlier of absolute expiry or 900 elapsed seconds.
  Recheck on every control, callback, return and render, including wake.
- Atomically consume the slot at read start. A duplicate cannot read or
  overwrite. An early callback cannot read. Mark unserved slots missed when
  their window closes. Never replay, retry, burst or shift the next deadline.
  If the single worker is busy at the next due instant, skip that slot even
  if the worker frees up before its callback arrives.
- Accept a return only when elapsed time since read start is **under two
  seconds**. At exactly two seconds the result is unknown, even when the
  timeout callback is late. Discard all late output. A timeout cannot
  guarantee the OS call stopped. Keep controls responsive and the descriptor
  pinned until it settles. Recheck grant, generation, binding, visibility,
  timeout and expiry before publishing. The start window limits starts only.
  A valid return can arrive after that window closes.

## How the operator stops it

- **Pause** immediately closes admission, advances generation, cancels pending
  read timers and makes prior readings historical. Show “Paused”, expiry, **Resume**
  and **Revoke**. Slots due during pause are skipped. Explicit resume can arm
  only future original slots with unchanged terms. A due but unstarted slot
  is skipped even if the window is still open. No extension. Mark an
  interrupted active attempt unknown and discard its result.
- **Revoke** is terminal, including while paused. Close admission, invalidate
  callbacks, clear rows and cancel timers. Show “Revoked · no further reads”.
  Expiry, lost binding, window closure or loss of private visibility likewise
  end the grant. Show the reason if still visible. Disclose any outstanding
  read as draining until finished. Never reopen on relaunch. No new grant
  while a read drains.
- Bound state to one grant, two slots and at most two rows in process memory.
  Keep only the illustrated fields, local fixture aliases, fixed failure codes
  and the control state needed for identity, deadlines and duplicate checks.
  Discard raw structures immediately, including unrelated
  mount metadata. No filenames, paths, accounts, credentials, transcripts,
  machine inventory, logs, analytics, exports or network traffic. Clear grant
  details and results at termination. While suspended, physical clearing may
  wait until execution resumes. Enforce expiry before any further use or
  display. No claim of forensic erasure.

## Acceptance cases

Walk these cases with synthetic times and values first. A native trial needs
separate owner authorization for the route, bounds and disposable fixture,
a private non-recording foreground view and fresh operator consent. Compare
actual read starts with the displayed rows independently on the selected
macOS build. Require zero target changes and zero sends in every case.
Keep only separately agreed, sanitized build, route and case verdicts.
If a boundary cannot be verified, keep H1 manual.

| Case | Stimulus using the preview above | Required result |
| --- | --- | --- |
| Consent | Decline, omit each field in turn, enable notifications, or change target, time, cadence or destination after preview | Off, zero timers and reads. A new preview and opt-in are required. |
| Useful result | Return 327,680 then 196,608 available blocks of 4,096 bytes at the example times | Exactly the two rows above. Separately check 262,144 blocks gives equality and zero gives below. |
| Late or missed | Deliver slot one at 14:05:30 or together with slot two at 14:10:02 | First missed, no read for it. Only slot two can read. A delivery before 14:05 cannot read either. |
| Duplicate | Deliver both copies of slot one concurrently, then again after return | Exactly one read and one row for that slot. A failure consumes it too. |
| Deadline | Start at 14:05:00.500. Return at 14:05:02.499 or 14:05:02.500 before the timeout callback in separate trials | The first return is eligible. The second is unknown. One read in each trial. |
| Pause | Pause at 14:04, resume at 14:06, deliver a canceled callback | First skipped, second still due at 14:10. Remain paused past expiry in a repeat and verify resume is unavailable. |
| Resume | First returns at 14:05:01. Pause at 14:05:05 and resume at 14:05:15 | At 14:05:20 the first row is historical, 19 seconds old. Only the 14:10 slot remains eligible. |
| Queued work | Queue at 14:05:01, revoke before the worker gets control at 14:05:02 | Zero reads, including from the queued callback. |
| Revoke | Revoke before a read, during it, after it and while paused in separate trials | Zero new starts after revocation, no late publication, empty view apart from control status. Old callbacks stay invalid even under a new grant. |
| Expiry | Deliver at exactly 14:15, sleep through expiry, roll UTC back, jump it ahead or restart | No extension or restored grant. No reads or redisplay after expiry. Clock conflicts fail closed. |
| Partial | First succeeds, second denies access, lacks fields or overflows | Keep first historical. Second unknown with reason. No current capacity claim. |
| Stalled | First blocks through 14:10:00, returns at 14:10:01, second callback arrives at 14:10:03 | One read total. First unknown, second skipped busy, discard late return. Revoke remains usable. |
| Wrong target | Substitute a same-name path, supply an ambiguous handle or return a different filesystem ID | Never follow the path. Refuse ambiguity before reading. On mismatch end with unknown target status and no values. |
| Privacy | Include sentinel strings in unused mount fields, hide the window, then reopen | No sentinel in rows or output, no saved state or outbound effects, new view off. |

Reuse the existing H1 expectations for [partial results](../../tests/fixtures/cleanup.json#L5-L19)
and [inspection only](../../tests/fixtures/cleanup.json#L175-L189).
Apply their uncertainty and no-deletion rules without adding their other
probes. These scenarios have no scheduler coverage.

## Out of scope

No background service, persistent schedule, notification, account or session
operation, installation, provider lookup, Home Assistant integration, cleanup,
repair or host mutation. Future maintenance requires separate authority,
preconditions and recovery design. This proposal changes no release claims.

# Native handoff

1. Resolve the source host, surface, native ID, original workspace and current activity.
2. Inspect bounded native provenance for a destination already associated with that source. When reusing one, compare its latest available history point with the source's and report any gap before continuation; an unreadable or ambiguous comparison remains unknown.
3. Establish what the native route actually does. Outcomes include native resume, native import, fork, new conversation with a context note, or unavailable. Reading a transcript or changing a listing/archive state alone establishes no continuation.
4. Perform the requested operation once, after exact-target and normal-input/control checks. Reconcile any unknown receipt passively before another attempt. Verify destination host, app, account, native ID, workspace and history actually available there, as applicable.
5. Use a note directly when the user asks for a fresh conversation with context. If the requested native continuation is unavailable, report the observed capability gap. A note-only option starts a new conversation with a new identity and no imported-history claim. Send the note only when the user instructed it. Required note fields are source host/surface/native ID, original workspace, current goal, next step, pending actions, known or unknown receipts, and relevant artifact pointers. Mark unknown receipts explicitly for passive reconciliation without replay. Preserve source originals and provenance.

Do not create another import when the intended native destination already exists. If its history is missing newer source context, supply only the missing context through an explicitly authorized note update to that destination. Include source provenance, goal/next step, pending actions and unknown receipts; the note adds context, not imported history or a new continuation authority. Reconcile an unknown receipt for the same update before sending, and never replay unknown actions. A live source may still be writing; establish which continuation is intended without silently stopping it or starting competing work.

## Hand the current directory to Claude Desktop

Copy this request into the **source** conversation. Use the source's actual worktree path in Desktop's folder picker. Before sending the private note, verify the destination's native ID and working directory. A project can contain several worktrees with the same display name.

> Use Groundskeeper to hand this work to Claude Desktop in this exact working directory. Use my existing sign-ins and leave any required reauthentication to me. Save a private note with the goal, decisions, changes, checks, pending actions and next step. Open one fresh local Code session in Desktop, or reuse the one already created for this handoff. Name it and send the note once. Turn on Remote Control for that session only. Have Claude read the note and say where it will pick up. Verify that exchange in the remote viewer and give me its link. Pause work here and transfer any existing run lock using the project's procedure. Then let Claude continue.

Verify the note was received through a successful read of the intended file or
a reply citing a detail available only in the note. A request to read it shows
that Claude started the operation. If the source owns a live run, let the
destination do independent checks while the source quiesces. Transfer the
existing reservation only after the source has stopped live work and the
user has authorized the handoff. Follow the project's ownership rules. For an
in-place transfer, check that the source still owns the record, update its owner,
then have the destination read **its native ID from the updated record** before
starting live work. Leave the reservation in place if delivery or ownership is uncertain. Runs without a lock need none.

## Known distinctions

- Codex has exposed imported-history source-path mappings and paginated native history. Missing legacy JSONL does not establish that history is lost. Inspect the selected conversation's native route.
- An inspected Cursor importer reads Claude transcript content in place before creating a Cursor continuation. Preserve source files. A Cursor-local archive flag does not prove the Claude source was archived.
- Inspected Grok Bot foreign-agent discovery inventories state; that is not proof of full transcript import.
- Personal Muse session-history import is unknown. Memory import and a skill loading are not proof of conversation continuation or Mac execution.

These are dated route observations, not universal promises across versions. Native conversation continuity and remote UI backfill are independent outcomes.

The default is to keep workspaces and transcripts in place. Moving or copying requires explicit authorization and an established gap in the native route. Establish the missing content and requested destination first, preserve source originals, avoid duplicate imports and never transfer credentials. Add no session registry, transcript converter or sync service.

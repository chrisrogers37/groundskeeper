# Native handoff

1. Resolve the source host, surface, native ID, original workspace and current activity.
2. Inspect bounded native provenance for a destination already associated with that source.
3. Establish the route's actual effect: reads in place, imports a snapshot, resumes, forks, or changes an application's listing/archive state.
4. Perform only the requested operation. Verify the destination ID, workspace and history actually available there.
5. Add a concise note for missing context, particularly pending actions and uncertain receipts. Keep source originals and provenance.

Do not create another import when the intended native destination already exists. A live source may still be writing; establish which continuation is intended without silently stopping it or starting competing work.

## Known distinctions

- Codex has exposed imported-history source-path mappings and paginated native history. Missing legacy JSONL does not establish that history is lost. Inspect the selected conversation's native route.
- An inspected Cursor importer reads Claude transcript content in place before creating a Cursor continuation. Preserve source files. A Cursor-local archive flag does not prove the Claude source was archived.
- Inspected Grok Bot foreign-agent discovery inventories state; that is not proof of full transcript import.
- Personal Muse session-history import is unknown. Memory import and a skill loading are not proof of conversation continuation or Mac execution.

These are dated route observations, not universal promises across versions. Native conversation continuity and remote UI backfill are independent outcomes.

Moving workspaces or copying transcripts is an explicit exception when native discovery cannot supply required content. Establish the missing content and requested destination first, preserve source originals, avoid duplicate imports and never transfer credentials. Add no session registry, transcript converter or sync service.

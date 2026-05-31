# Quality Checks

Run completion checks before declaring work done.

## General Checks

- Did the task match the user's actual goal?
- Were critical ambiguities resolved?
- Were durable AI-authored outputs saved to `00_收件箱/` if they are unreviewed?
- Were ephemeral chat answers kept out of the file system unless the user asked to save them?
- Were formal indexes updated after formal changes?
- Are important conclusions sourced?
- Are uncertain facts marked `待确认`?
- Were cleanup candidates only proposed, not deleted?
- Was Git commit requested before committing?

## Daily Review Checks

- Rule files loaded before plan.
- Inbox scanned.
- Git changes considered.
- Tasks updated or explicitly deferred.
- AI opportunity scan performed.
- Pending outputs listed.
- Tomorrow preparation identified.

## Report

Finish with:

- Completed work.
- Pending review items.
- User decisions needed.
- Risks or assumptions.
- Git status or commit result.

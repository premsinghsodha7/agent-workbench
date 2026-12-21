---
name: release-readiness
description: Prepare a reviewable software release and verify its version, source, checks, and notes.
---

# Release readiness

Use for a requested software release or release candidate. Identify the intended version and channel, the exact source commit, compatibility changes, and who is authorized to publish. Inspect existing tags and release notes before choosing a new version.

Verify the version and tag match, required checks apply to that commit, and notes distinguish shipped changes from pending work. Check release artifacts and third-party notices when applicable. Report the evidence, unresolved risks, and rollback or recovery options. A draft, tag, or passing CI is not proof that a release was published or installed successfully.

Creating tags, publishing, and distributing artifacts require the permissions and authorization appropriate to the task. Follow the repository's release process and never overwrite an existing tag.

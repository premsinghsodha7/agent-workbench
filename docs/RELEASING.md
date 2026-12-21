# Versioning and releases

Agent Workbench uses a `VERSION` file containing a semantic version and matching `v`-prefixed Git tag, for example `0.1.0` and `v0.1.0`. Before 1.0, compatibility may change between minor versions; release notes should call out breaking changes and migration steps. `scripts/check_release.py` accepts the core version and optional prerelease identifiers, without build metadata. The [changelog](../CHANGELOG.md) records changes; an unreleased heading is not evidence of a published release.

## Prepare a release

1. Choose a version and channel that match the changes. Check existing GitHub tags and releases; never move or reuse an existing tag. Update `VERSION` and the changelog through the normal pull-request process.
2. Identify the exact merged `main` commit, review third-party notices, run the relevant local checks, and verify required CI and human review for that commit. A passing CI run does not prove model quality or security.
3. Run `python3 scripts/check_release.py --tag v0.1.0` with the intended tag. The command checks version formatting and equality; it does **not** check GitHub, CI, tag existence, or publish anything.
4. Once the release is authorized and ready, create an annotated tag on the verified commit and push that tag. The tag-triggered workflow checks that the commit is in `main` history and the tag matches `VERSION`, then creates a **draft prerelease** with generated notes. A tag is a public repository change; inspect the target before pushing it.
5. Review the draft notes, version, commit, compatibility notes, and source archives in GitHub. Publishing or changing its prerelease status is a separate explicit release action. Verify the published release and its tag afterward.

```sh
python3 scripts/check_release.py --tag v0.1.0
git tag -a v0.1.0 <verified-main-commit> -m "Agent Workbench v0.1.0"
git push origin v0.1.0
```

Replace the example version and commit with the intended values. These commands are illustrative: this repository may not yet have that tag or a release. The workflow requires GitHub Actions permission to create a release draft; inspect the run if creation fails. Do not include credentials, private content, or unverified claims in release notes. Drafts and tags are not proof that a release has been published or independently tested.

For a structured review, use [release-readiness](../skills/release-readiness/SKILL.md). GitHub documents [release creation and generated notes](https://cli.github.com/manual/gh_release_create).

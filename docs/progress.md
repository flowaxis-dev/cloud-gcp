# Engineering checkpoint

## 2026-12-19

Initial preview on feature/offline-adapter for release/0.1.0. Tests cover immutable references, substitution, changed bytes and invalid paths. Check the [candidate PR](https://github.com/flowaxis-dev/cloud-gcp/pulls?q=is%3Apr+head%3Afeature%2Foffline-adapter) for exact results. Qualify a Core contract, dependency policy and compatibility matrix before enabling this adapter.

## 2026-12-26 · Core pin

The Core reusable workflows in this repository are pinned to the commit of v2.1.0, `f1f4c97c6bd4cab9e2c6f4884ad33e305330a731`. Verified by the pull request checks only. No cloud qualification.

## 2026-12-26 · Release flow

`release-flow.yml` calls the flow of Core `v2.1.0`: it opens the pull requests from a change to `release/X.Y.Z` and from there to `main`, and the merge into `main` creates the tag. People only merge. The first tag of the flow in this repository is `v0.1.0`. No library code changed.

## 2026-12-29 · GitHub App in the release flow

`release-flow.yml` and the review check use Core `v3.0.0`. The pull requests of the flow are opened with a token of the GitHub App in `FLOW_APP_CLIENT_ID` and `FLOW_APP_PRIVATE_KEY` instead of `FLOW_TOKEN`, so their checks start without a click. Without the App the run fails and says what is missing. The tag still uses `GITHUB_TOKEN`.

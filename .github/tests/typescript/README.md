# TypeScript sample validation

The workflow builds the recipe, chat, search and image TypeScript samples using
their exact lockfiles. It tests both a current-default-branch baseline and a clean
merge of the selected pull request into that same baseline. Application source,
model defaults and lockfiles are not changed by the validation tools.

On a pull request, changes to any of those apps, this test directory or the
workflow trigger all four samples. This also lets a pull request introducing
the workflow test the baseline apps before the workflow is merged.

## Manual checks

After human review and merging the workflow into the default branch, run
**TypeScript sample validation** from that branch in the Actions interface.
Supply a positive `target_pr` number from this repository. Optionally supply
`expected_head_sha` to reject a run if the PR head changed.

The workflow resolves the current default branch once and shares that exact
baseline across all jobs. A missing ref, unexpected head, unresolved merge base
or merge conflict fails the run. Fetching history is bounded; older branches
without a common ancestor in the fetched history need maintainer attention.
The test tools come from the workflow revision, not the selected candidate.
Manual results belong to the workflow run; the workflow does not post comments
or create check runs on the target PR.

## What the tests prove

Each app has separate baseline and candidate clean installs, fresh builds and
checks of the compiled JavaScript using the installed SDK. Synthetic HTTP
fixtures check request routes, authentication shape, deployment overrides,
Responses parameters, embedding similarities, PNG bytes and provider failures.
An error log is not accepted as a successful response just because the process
exits zero. The actual `npm start` entrypoint is also exercised with a bounded
watcher process group.

Runtime credentials and deployment names are fixture-only values. The preload
guard permits only the loopback fixture server and bounds requests; child
processes do not inherit cloud credentials. No raw child/server logs or build
artifacts are uploaded. The guard checks normal SDK transports, not arbitrary
hostile code. Candidate package/build scripts still execute on a fresh hosted
runner without supplied Azure credentials; this is not a security sandbox for
hostile candidate code. Dependency lifecycle scripts are disabled.

These are API-contract tests, not live Azure tests, model-quality evaluations,
model-lifecycle approval, or a replacement for required human review.

## Local helper checks

With Node.js 22, run the dependency-free helper tests:

```shell
node --test .github/tests/typescript/helpers.test.mjs
```

The full runtime runner expects the workflow's baseline/candidate workspace
layout and Linux process-group behavior. Missing packages or builds fail; there
is no source-mock fallback. Use the exact lockfiles without substituting package
versions to obtain a passing result.

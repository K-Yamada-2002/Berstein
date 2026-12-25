# Contributing to Berstein

Pull requests and issues are welcome in English or Japanese. You do not need to have a new interval to contribute: reproducing a result, finding a mistake, simplifying a proof, or isolating where a construction fails is useful.

## What to include

- **Claim and scope.** State the interval, gap, point, or obstruction, and whether it concerns $M$, $L$, or just a restricted family. Distinguish a proof, a conditional result, and a numerical observation. A failed search does not prove a spectral gap.
- **Input and replay.** Give the input words or certificate, the base commit, a command to reproduce the result, and what the command should output. For a large data file, start with a description, sizes, and hashes rather than adding a large binary without discussion.
- **What changed.** If you changed the method, say why and record the change in [docs/method-changes.md](docs/method-changes.md). Pure explorations can be draft PRs; please say what remains unchecked.

## How proposals are checked

Where possible, proposals are submitted as data that can be checked with an already reviewed verifier. This lets the recurring research workflow replay a check without executing code from the submitted branch. A PR is not run or merged simply because it was opened. Changes to the verifier, proof assumptions, or workflows require separate review. Verified contributions can be incorporated after review; unchecked or failed experiments do not go into the interval figure.

For interval claims, a finite table passing a check is only one part of the proof. Also show that the entrance bands cover the claimed range, that noncentral positions satisfy the required bounds, and that the infinite construction yields membership in the stated spectrum. Please state separately which of these steps, if any, are formalized in Lean.

See the [research guide](docs/research-guide.md) for the pinned upstream, verification commands, and the interval registry. Do not include credentials, private data, or machine-specific access instructions in a contribution.

### Theoretical contributions

When adding a structural or analytical result, update [the theory index](theory/README.md) with its precise statement, hypotheses, proof and any computational dependencies. Keep unreviewed analytical arguments in the draft index until the proof has been independently reviewed. Put new exploratory methods in the existing method-change record and keep reproducible certificate sources in their original research directories.

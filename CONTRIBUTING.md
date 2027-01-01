# Reproducing and reviewing the work

Choose one case from [the contribution map](CONTRIBUTIONS.md), run the pinned public edition with fictional inputs, and report what changed.

Before reporting a problem, check whether the same behavior is already recorded in the [engineering case notes](ENGINEERING-CASE-NOTES.md), [changelog](CHANGELOG.md) or [existing public issues](https://github.com/kpb-research/showcase/issues). A useful report distinguishes the observed failure from a proposed cause or possible fix.

The [source map](SOURCE-MAP.md) points to the precise public source and tests. Use the repository issue form for a sanitized reviewer report; see [security reporting boundaries](SECURITY.md) before sharing sensitive findings.

For a reproducible report, include:
- Exact repository and commit, environment and launch command.
- A minimal fictional input, expected decision, observed decision and output.
- Which fact changed and what must remain unchanged.
- Whether the result was an application/browser observation, deterministic test, or saved/reopened artifact; include limitations.

For an authorized repository change, use the [maintainer PR checklist](.github/PULL_REQUEST_TEMPLATE.md). A documentation-only update is not a product release.

Before proposing a change, locate the failing behavior, preserve the predecessor, and prefer one bounded repair with a regression case. Use `python3 -B scripts/verify_showcase.py` for this index and `python3 -B -m unittest discover -s tests -v` for the link regression cases. The source projects have their own test instructions.

Do not submit broker records, keys, identifiers, personal data, private prompts, hidden test oracles, copyrighted third-party datasets or other restricted material. Do not use public issues for sensitive vulnerabilities or records. Public source here is provided for inspection and the stated reviewer exercises; this guide does not grant an additional redistribution license or imply production support.

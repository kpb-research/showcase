# Run the public reviewer locally

[Quickstart](README.md#quickstart) · [First exercise](REVIEW.md#first-exercise-outcome-os-a) · [Exact public source](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345)

The public integrated reviewer runs eight fictional exercises. It does not require a ChatGPT account, an API key, a real financial account or a paid model call.

## Requirements

| Requirement | Check |
| --- | --- |
| Python 3.12 | `python3.12 --version` |
| Node.js 24 on PATH | `node --version` |
| Git for initial source fetch | `git --version` |
| Local POSIX filesystem, zlib, writable folder | Use a new checkout or extraction |
| Modern browser | Open the loopback address printed by the launcher |

If the command `python3.12` is not available but `python3 --version` reports Python 3.12, use `python3` consistently instead. The app, CLI smoke and standard tests need no npm or Python package installation. Optional browser tests have separate dependencies. The public source documents POSIX requirements; this guide does not certify every OS/browser combination.

## Start from Git

In a new writable working folder:

```sh
git clone https://github.com/kpb-research/portfolio-reviewer.git
cd portfolio-reviewer
git checkout ff25fd773b0af1c08ef6966166bed097d1801345
python3.12 review.py setup
python3.12 review.py doctor
python3.12 review.py serve
```

Initial setup fetches the ten exact public source pins over Git HTTPS. The **doctor** step checks the installed source inventory. After setup, the local app and verification run offline unless you follow an explicitly external link.

When the server prints its address, open that address in a browser. Keep Terminal open during the exercise. Use Ctrl+C to stop the listener. Use a separate browser profile if possible; do not enter private or real account data.

## If you already have a portable reviewer kit

Use that kit's own START_HERE and launcher instructions. It may already contain the pinned sources; do not run setup over its preloaded files. Save output files outside the preserved kit, and use a new copy for experiments. The public Git checkout and a separately supplied private reviewer kit are distinct releases.

## Troubleshooting

| Symptom | Action |
| --- | --- |
| Python or Node version is wrong | Stop before setup and use the documented runtime version. No system installation is required by this guide itself. |
| A source fetch or doctor check fails | Keep the suspect copy unchanged. Check the exact commit and retry in a fresh directory with Git access. Do not regenerate checksums to hide a mismatch. For an already prepared offline cache, see the upstream [offline setup instructions](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345). |
| Default port is occupied | Stop the attempted launcher; run `python3.12 review.py serve --port 0`. Use the actual printed address, not a hard-coded port. |
| A previous run is not visible | Reopen the saved `.kpb.json` within the same reviewer edition and matching runtime versions. An original app session uses its saved local browser profile and port. Earlier permission can expire; start a new exercise rather than bypassing the limit. |
| Input correction is incomplete or invalid | This can be an expected refusal. Complete or explicitly resolve the relevant fact; do not turn missing evidence into zero. Record the exact observed behavior if it differs from the case guide. |

## Optional verification

From the configured checkout:

```sh
python3.12 review.py smoke --out evidence
python3.12 -B -m unittest discover -s tests -v
```

Use a fresh output directory. The optional browser suite and platform-specific dependencies are documented in the [exact upstream source README](https://github.com/kpb-research/portfolio-reviewer/tree/ff25fd773b0af1c08ef6966166bed097d1801345).

The smoke test, automated browser check, independent receiver evidence and actual user experience are different tests. If something fails, report the exact pin, environment, expected and actual result, and any redacted diagnostic evidence using [CONTRIBUTING.md](CONTRIBUTING.md).

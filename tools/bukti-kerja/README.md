# Bukti Kerja · Proof of work

A small, original offline-first web app for checking whether a claim has evidence on the exact revision, environment and expectation. An earlier positive observation cannot authorize a new target. Negative evidence takes precedence. Built as a separate experiment on 19 December 2026, not another PoC engine or a native agent product.

## Try it in one minute

Open [the single-file application](source/BUKTI-KERJA.html) locally, or serve the preserved PWA:

```sh
cd tools/bukti-kerja/source
python3 -m http.server 8931 --bind 127.0.0.1
```

Open http://127.0.0.1:8931/ in a modern browser. The original interface is Indonesian.

1. Click **Muat contoh fiktif** (load fictional examples). Expect 3 claims, 1 matching evidence, 2 needing attention.
2. On the first card, open **Ubah target** (change target), change revision `rev-3` to `rev-4` and choose **Simpan target** (save target). Expect the first claim to become **Belum terbukti** (unproven), with its earlier evidence retained. The other two claims stay unchanged.
3. Reload; the changed target and withheld status persist in that local browser origin. No account or API is required. Use fictional inputs only; do not upload or share private backups.

## Verify

```sh
cd tools/bukti-kerja/source
node --test core.test.js
```

The 12 original source, asset, README and test files are preserved byte-for-byte. Original ZIP SHA-256: `62e6e26c93e10baf6dc206243bec98bcb4a0b4ef5c48a6f3e919d83c6ca497d7`. On 1 January 2027, Node 24.24.0 returned 7/7 core tests, and a local browser verified the three-case demo, revision-only change, retained historical evidence and reload. The original browser test has environment-specific Chromium assumptions; it is retained as history, not prescribed as a general secure browser setup. No offline-reload, native app, multiuser, human acceptance or hosted production claim is made by this smoke check.

The [original README](source/README.md) records the historical private experiment. This bounded source copy is now released for inspection and fictional reproduction with owner approval. No additional redistribution license is granted. No private backup, account policy, plugin install wrapper or personal records are included.

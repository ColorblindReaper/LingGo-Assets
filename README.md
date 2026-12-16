# LingGo Assets

Public data-only distribution for the LingGo offline translator. **The application source code, signing key and user data are not included.**

## Offline dictionaries

- Chinese → Russian: 大БКРС (verified 2026-12-16 original daily dump, unchanged).

- Chinese → Russian: Russian Wiktionary / Kaikki, words and Han characters.
- Japanese → Russian: Russian Wiktionary / Kaikki, words.

The original JSONL files are gzip-compressed without altering their records. Each immutable release contains a manifest with exact sizes, SHA-256 checksums, original source URLs and attribution.

[Latest dictionary release](https://github.com/ColorblindReaper/LingGo-Assets/releases/latest) · [Download manifest](https://github.com/ColorblindReaper/LingGo-Assets/releases/latest/download/dictionary-manifest.json)

LingGo 2.4.3 and later can use the Kaikki endpoint without authentication. BKRS mirror support begins in 2.4.4; the original provider remains a fallback.

### Data licensing and attribution

Data: Russian Wiktionary contributors, extracted by Kaikki / Wiktextract (Tatu Ylonen). [Original Wiktionary and contribution history](https://ru.wiktionary.org/) · [Kaikki source and licensing information](https://kaikki.org/ruwiktionary/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

BKRS: contributions from 大БКРС ([source](https://bkrs.info/), [original usage terms](https://bkrs.info/p47)). The source explicitly permits use of its databases for any purpose. The approved 2026-12-16 archive is reproduced unchanged, with attribution, pinned SHA-256 and rechecked source terms. Updating to a different BKRS snapshot requires review. BKRS is not labelled CC BY-SA.

Each release includes ATTRIBUTION.txt and source URLs. WARODAI and model weights are not mirrored; redistribution requires independent review of their terms. The helper script and workflow here prepare public data only, not the LingGo app.

To publish a fresh snapshot, manually run **Publish offline dictionary data** in Actions. Existing tagged releases remain available.

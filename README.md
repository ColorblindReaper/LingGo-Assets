# LingGo Assets

Public data-only distribution for the LingGo offline translator. **The application source code, signing key and user data are not included.**

## Offline dictionaries

- Chinese → Russian: Russian Wiktionary / Kaikki, words and Han characters.
- Japanese → Russian: Russian Wiktionary / Kaikki, words.

The original JSONL files are gzip-compressed without altering their records. Each immutable release contains a manifest with exact sizes, SHA-256 checksums, original source URLs and attribution.

[Latest dictionary release](https://github.com/ColorblindReaper/LingGo-Assets/releases/latest) · [Download manifest](https://github.com/ColorblindReaper/LingGo-Assets/releases/latest/download/dictionary-manifest.json)

LingGo 2.4.3 and later can use this download endpoint without authentication, with the original provider as fallback.

### Data licensing and attribution

Data: Russian Wiktionary contributors, extracted by Kaikki / Wiktextract (Tatu Ylonen). [Original Wiktionary and contribution history](https://ru.wiktionary.org/) · [Kaikki source and licensing information](https://kaikki.org/ruwiktionary/) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Each release includes ATTRIBUTION.txt and source URLs. BKRS, WARODAI and model weights are not mirrored in this first release; redistribution requires independent review of their terms. The helper script and workflow here prepare public data only, not the LingGo app.

To publish a fresh snapshot, manually run **Publish offline dictionary data** in Actions. Existing tagged releases remain available.

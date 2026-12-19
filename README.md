# ERP Knowledge Atlas

**A study guide for SAP S/4HANA.** An interactive 3D map for two kinds of readers: people who already work in SAP, and IT professionals switching into it. It shows how the modules, master data and processes fit together, explains each topic in plain language, and backs every fact with numbered sources. Until version 8.9 it was called "The SAP Knowledge Graph"; it was renamed because that is also the name of an SAP product.

**Open it:** https://vuhasrith.github.io/ERP-Knowledge-Atlas/

**PDF version:** [erp-knowledge-atlas.pdf](erp-knowledge-atlas.pdf) (printable book of every topic, T-code card, scenario, interview question and source; rebuild with `python3 tools/pdf_html.py && node tools/make_pdf.cjs`).

> Independent study guide. Not official SAP documentation, and not affiliated with, sponsored or endorsed by SAP SE. SAP, S/4HANA, SAP Fiori and other SAP products and services mentioned are trademark(s) or registered trademark(s) of SAP SE or its affiliates in Germany and in other countries.

## What's inside (version 9.0)

| | |
|---|---|
| Areas and topics | 13 areas, 102 topics, each with tabs: Understand, Connections, Configure, Run, Check yourself |
| Connections | 176 links between topics, each with a "how it works" explanation |
| Journeys | 16 step-by-step flows such as Order-to-Cash and Procure-to-Pay |
| T-code cards | 334 cards: what it does, how you run it, why, what it changes, and what is different in S/4HANA |
| Scenarios | 52 business situations with journal entries and a posting simulator |
| T-codes & Fiori | SAP's catalog of 10,638 classic T-codes and 3,329 Fiori apps, with an Old → New translator |
| Interview practice | 762 questions with spaced repetition |
| Sources | 503 |

**New in 9.6: Practice ledger.** Post any scenario simulator into your own sandbox ledger: journal, trial balance, account line items, reversal, process paths, and export as CSV or an OCEL 2.0 event log. **Interview practice** uses FSRS spaced repetition with an interview-day recall forecast (9.4).

Other features: **Ask the guide** (type a task in your own words), module cheat sheets, Learn mode, a Lens switch ("Working in SAP" / "Switching into SAP"), suggested corrections, light and dark themes, a phone layout, and reduced motion when your system asks for it. The page is part of the [Knowledge Nebula](https://github.com/vuhasrith/knowledge-nebula), which shares its engine.

**Works offline:** each page is one self-contained file. The 3D library (three.js r187) and the Manrope font are built in, so nothing loads from the internet. Licences: [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

**Use it offline:** download this repository (Code › Download ZIP), unzip it and double-click `index.html`. On the GitHub Pages site you can also install it as an app (Chrome/Edge: *Install* in the address bar; phone: *Add to Home screen*); the app opens without internet and updates when online. Move your progress between copies or browsers with **Settings › Save backup file / Restore from file**.

## How accuracy works

- **The build enforces it.** `python3 tools/build.py` stops if any T-code row, configuration step, block, quiz question or explained connection has no source, uses an unknown source, or uses a validity tag not listed in `meta.validTags`. Gaps that are shown as placeholders (blank T-codes, unconfirmed IMG paths) are listed in [GAP-REPORT.md](GAP-REPORT.md).

- **Every fact has a source.** Sources are numbered on each topic and listed in the data file.
- **Every fact has a validity tag**, such as "ECC 6.0", "S/4HANA 2023+" or "Cloud editions", because SAP behaviour differs by release.
- **Confidence tiers:** Tier 1 is SAP Help, release notes and roadmaps. Tier 2 is SAP Learning and openSAP. Tier 3 is SAP Community posts, cross-checked. Tier 4 is consultancy or analyst material, used only for context. Learner course notes and contributed files are labelled as such.
- **Nothing is invented.** T-codes, tables, app IDs, release names and dates that couldn't be verified were left out.
- **Paraphrased, not copied.** The text is written in plain language and links to SAP's own documentation rather than reproducing it.

SAP changes quickly. Check SAP Help and the SAP Notes for your release before configuring a real system. Tax and legal rules (for example India GST) change by notification, so check the official government source too.

## How it's built

The page is one self-contained HTML file with no external network calls.

```
index.html                     the page that GitHub Pages serves (generated)
data/sap-knowledge-graph.json  the knowledge model: the single source of truth
src/template.html              layout, styles and the interactive map (vanilla JS + SVG)
tools/build.py                 puts the data into the template to make index.html
CHANGELOG.md                   generated from the change log in the data file
```

The knowledge model has these parts:

- `meta`: guide version, last updated date, change log and the About text
- `sources`: every source, with label, URL and tier
- `clusters`: the groups shown on the map
- `nodes`: one per topic, with summary, facts, archive and the topic tabs (`why`, `how`, `blocks`, `change`, `config`, `apps`, `quiz` and more)
- `edges`: the connections between topics, each with a label and a "how" explanation
- `flows`: the journeys, each a list of steps on topic nodes

### Change the guide

You need Python 3.8 or later and nothing else.

1. Edit `data/sap-knowledge-graph.json`. Add a source to `sources` first, then cite its id. Add a change log entry at the top of `meta.changelog` and bump `meta.guideVersion`.
2. Run `python3 tools/build.py`. It checks that every edge and journey points at a real topic, then rewrites `index.html` and `CHANGELOG.md`.
3. Open `index.html` in a browser to check it, then commit.

`python3 tools/build.py --check` tells you whether `index.html` is out of date with the data. If you edited a built page directly, `python3 tools/build.py --extract` copies its JSON back into the data file.

## Corrections

Found something wrong or out of date? Please [open an issue](https://github.com/vuhasrith/ERP-Knowledge-Atlas/issues) with the topic, what's wrong, and a source (SAP Help, an SAP Note or release notes) if you have one.

## License

- **Guide content** (the knowledge model in `data/` and the text shown on the page) is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You can share and adapt it, including commercially, as long as you give credit, link to the license and say if you changed it. Suggested credit: *"ERP Knowledge Atlas" by vuhasrith, CC BY 4.0, https://github.com/vuhasrith/ERP-Knowledge-Atlas*
- **Code** (`src/template.html` scripts and styles, and `tools/`) is licensed under the [MIT License](LICENSE-CODE).

The license covers this project's own writing and code. SAP product names, T-codes, menu paths and app IDs are facts about SAP's software and remain SAP's trademarks or terms. Linked sources keep their own terms.

Built and kept up to date with Claude (Anthropic).

# The SAP Knowledge Graph

An interactive, zoomable map of SAP for two kinds of readers: people who already work in SAP, and IT professionals switching into it. It shows how the modules, master data and processes fit together, explains each topic in plain language, and backs every fact with numbered sources.

**Open it:** https://vuhasrith.github.io/sap-knowledge-graph/

**PDF version:** [sap-knowledge-graph.pdf](sap-knowledge-graph.pdf) (printable book of every topic, journey, Fiori app list and source; rebuild with `python3 tools/pdf_html.py && node tools/make_pdf.cjs`).

> Independent study guide. Not official SAP documentation, and not affiliated with or endorsed by SAP SE. SAP, S/4HANA, SAP Fiori and other product names are trademarks of SAP SE.

## What's inside

| | |
|---|---|
| Clusters | 12, from Platform & technology and Finance to Logistics, People, Integration and Moving to S/4HANA |
| Topics | 73, each with tabs: Understand, Connections, Configure, Run, Check yourself |
| Connections | 129 links between topics, every one with a "how it works" explanation |
| Journeys | 15 animated step-by-step flows, such as Order-to-Cash, Procure-to-Pay, Record-to-Report and SAP Best Practices scope items |
| Configuration steps | 248 SPRO / Configure Your Solution steps with the path, T-code and what each one decides |
| Self-check questions | 111 |
| Sources | 302 |

**New in 4.0:** a **3D map** (drag to turn, pinch or scroll to zoom, tap to fly to a topic) and **modes**: Explore and Process, where a journey plays as a path through the map with Play, Pause and speed. The 3D view loads three.js r128 from cdnjs; without it, or without WebGL, the page uses the flat map. Settings cover map view, 3D quality, motion and labels. Links look like `#topic-gl` or `#journey-o2c`.

**New in 4.1:** **Learn** mode (an area's topics in order, then its questions) and **Interview practice** (121 explain-it questions plus about 220 T-code questions built only from sourced rows, with spaced repetition; progress stays in your browser and can be copied to another device). Link: `#mode-interview`.

Other features: a **Lens** switch ("Working in SAP" / "Switching into SAP"), ECC vs S/4HANA comparisons, Fiori app IDs on the Run tabs, an archive of superseded facts, light and dark themes, a phone layout, and reduced motion when your system asks for it.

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

Found something wrong or out of date? Please [open an issue](https://github.com/vuhasrith/sap-knowledge-graph/issues) with the topic, what's wrong, and a source (SAP Help, an SAP Note or release notes) if you have one.

## License

- **Guide content** (the knowledge model in `data/` and the text shown on the page) is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You can share and adapt it, including commercially, as long as you give credit, link to the license and say if you changed it. Suggested credit: *"The SAP Knowledge Graph" by vuhasrith, CC BY 4.0, https://github.com/vuhasrith/sap-knowledge-graph*
- **Code** (`src/template.html` scripts and styles, and `tools/`) is licensed under the [MIT License](LICENSE-CODE).

The license covers this project's own writing and code. SAP product names, T-codes, menu paths and app IDs are facts about SAP's software and remain SAP's trademarks or terms. Linked sources keep their own terms.

Built and kept up to date with Claude (Anthropic).

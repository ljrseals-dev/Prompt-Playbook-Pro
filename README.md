# Prompt Playbook Pro

Companion app for **The Prompting Playbook** by Lewis Seals & Laila Star Seals.

DOI: [10.5281/zenodo.23695867](https://doi.org/10.5281/zenodo.23695867)

A browser-based tool that puts the book's ten disciplines into practice.

## Tools

| Tool | Chapter |
|:---|:---|
| Eval Suite — build cases, record pass/fail, track pass rate | Ch. 4, 29 |
| Changelog — version history with hypotheses | Ch. 9, 17 |
| Hygiene Checklist — 12-point structural check | Ch. 5 |
| 5-Question Diagnostic — route any failure to the right fix | Ch. 41 |
| Patch Audit — log, test, and retire defensive rules | Ch. 12, 35 |

## Reusable engineering playbooks

- [5-Senses Hearings — real model acceptance playbook](prompts/5-senses-hearings/README.md)
- [Machine-readable work-order metadata](prompts/5-senses-hearings/work-order.json)
- [Twelve reusable prompts](prompts/5-senses-hearings/prompts.md)
- [MiniCPM-o 5.5 engineering and acceptance collection](prompts/minicpm-o-5.5/README.md)
- [MiniCPM-o 5.5 machine-readable work order](prompts/minicpm-o-5.5/work-order.json)
- [Twenty MiniCPM-o engineering prompts](prompts/minicpm-o-5.5/prompts.md)

The hearing playbook extends the Eval Suite, Changelog, Hygiene Checklist, Diagnostic and Patch Audit practices with model provenance, real inference, offline verification, privacy falsification and release evidence. It is a copy/adapt documentation resource; downstream projects do not acquire a runtime dependency on Prompt-Playbook-Pro.

- [Versioned master work-order schema and validator](docs/work-order-schema-and-validator.md)
- [Typed evidence record schema and authoring guide](docs/evidence-authoring.md)

## Usage

Open `index.html` in any modern browser. No build step. No dependencies.

For the hosted version with persistent storage, visit the published artifact on claude.ai.

## About the Book

*The Prompting Playbook: From Broken Prompts to Production Agents*

Lewis Seals & Laila Star Seals  
Published October 27, 2026 — Zenodo  
DOI: 10.5281/zenodo.23695867

## License

App: MIT  
Book content: © 2026 Lewis Seals & Laila Star Seals. All rights reserved.

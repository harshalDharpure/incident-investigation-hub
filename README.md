# Incident Investigation Hub

Build a time-bounded incident timeline from fictional alerts, deployments, and runbook notes.

> **Status: live interview prototype.** [Open the demo](https://incident-investigation-hub.vercel.app/). This is a deterministic incident replay, not a live monitoring integration, autonomous agent, or verified root-cause diagnosis. No live model has been connected.

## ✨ Try the workflow

1. Select **Investigate at 10:05** and run it.
2. Switch to **Investigate at 10:20** and compare the result.
3. Review the displayed evidence and limitations.

## 🚀 Run locally

Requires Python 3.10 or newer, with no external packages.

```powershell
python app.py
```

Open http://127.0.0.1:8011. Run `python -m unittest -v` to test the scenario logic. The public handler is limited to predefined fictional inputs. On 13 December 2026, its page and both backend scenarios were checked.

## 🧭 How it works

```mermaid
flowchart LR
    A[Fictional scenario] --> B[Domain workflow]
    B --> C[Calculated result and evidence]
    C --> D[Human interpretation]
```

## 🔍 What is still missing

This is a deterministic incident replay, not a live monitoring integration, autonomous agent, or verified root-cause diagnosis. The project does not yet implement retrieval-augmented generation, an external model, a persistent document store, production identity, independent security review, or production controls. No benchmark or AI-generated answer is claimed.

## 🤝 Explore the collection

The first project is [Team Knowledge Desk](https://github.com/harshalDharpure/team-knowledge-desk). Feedback on a reproducible issue or engineering trade-off is welcome.

## 🧩 The five-project collection

- [Team Knowledge Desk](https://github.com/harshalDharpure/team-knowledge-desk) · [Live demo](https://team-knowledge-desk.vercel.app/)
- [Financial Report Explorer](https://github.com/harshalDharpure/financial-report-explorer) · [Live demo](https://financial-report-explorer.vercel.app/)
- [Incident Investigation Hub](https://github.com/harshalDharpure/incident-investigation-hub) · [Live demo](https://incident-investigation-hub.vercel.app/)
- [Policy & Contract Tracker](https://github.com/harshalDharpure/policy-contract-tracker) · [Live demo](https://policy-contract-tracker.vercel.app/)
- [Retrieval Quality Workbench](https://github.com/harshalDharpure/retrieval-quality-workbench) · [Live demo](https://retrieval-quality-workbench.vercel.app/)

# Incident Investigation Hub

Build a time-bounded incident timeline from fictional alerts, deployments, and runbook notes.

> **Status: local interview prototype.** This is a deterministic incident replay, not a live monitoring integration, autonomous agent, or verified root-cause diagnosis. No live model has been connected.

## ✨ Try the workflow

1. Select **Investigate at 10:05** and run it.
2. Switch to **Investigate at 10:20** and compare the result.
3. Review the displayed evidence and limitations.

## 🚀 Run locally

Requires Python 3.10 or newer, with no external packages.

```powershell
python app.py
```

Open http://127.0.0.1:8011. Run `python -m unittest -v` to test the scenario logic. The public handler is limited to predefined fictional inputs.

## 🧭 How it works

```mermaid
flowchart LR
    A[Fictional scenario] --> B[Domain workflow]
    B --> C[Calculated result and evidence]
    C --> D[Human interpretation]
```

## 🔍 What is still missing

This is a deterministic incident replay, not a live monitoring integration, autonomous agent, or verified root-cause diagnosis. The project does not yet implement retrieval-augmented generation, an external model, a persistent document store, production identity, independent security review, or a production deployment. No benchmark or AI-generated answer is claimed.

## 🤝 Explore the collection

The first project is [Team Knowledge Desk](https://github.com/harshalDharpure/team-knowledge-desk). Feedback on a reproducible issue or engineering trade-off is welcome.

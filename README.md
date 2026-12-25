# Intent-Based Cisco IOS Compliance Assistant

ENTC 689 course prototype: transform a policy document into candidate rules, normalize the rules, evaluate Cisco IOS configurations deterministically, and produce an explainable HTML report. Unresolved controls can receive AI-assisted suggestions, separately identified from deterministic outcomes.

## Pipeline

```mermaid
flowchart LR
    PDF[Policy PDF] --> Extract[AI rule extraction]
    Extract --> Norm[Rule normalization]
    Config[IOS configuration] --> Eval[Deterministic checker]
    Norm --> Eval
    Eval --> Report[HTML and JSON]
    Eval -->|Ambiguous rules| Review[Advisory AI review]
    Review --> Report
```

## Offline demo (no API key, no dependencies)

```bash
python offline_demo.py
python -m unittest -v test_offline_demo
```

The demo exercises the actual `normalize.py` and `checks_ios.py` modules on three synthetic, illustrative rules. It generates one PASS, one FAIL, and one NEEDS_HUMAN_REVIEW in `runs/offline-demo/`. Open `report.html` in your browser. These rules are not a CIS benchmark or a certification assessment.

## Full local application

Python 3.10+ is recommended.
```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
# Copy .env.example to .env and set your authorized TAMU API key locally.
python UserInterface.py
```

Open the local Gradio page, upload an authorized policy PDF and a sanitized Cisco IOS configuration, then select the strictness and generate a report. The UI uses your configured TAMU endpoint for model-based rule extraction and review. Policy text and selected configuration evidence may be sent to that service. Do not upload production credentials or sensitive network configurations. Never commit your `.env` file.

| File | Purpose |
|---|---|
| `UserInterface.py` | Gradio interface, PDF parsing, model calls and reporting |
| `normalize.py` | Converts extracted candidates to structured rules |
| `checks_ios.py` | Cisco IOS parser, deterministic evaluation and report generation |
| `offline_demo.py` | Synthetic deterministic demonstration |
| `*_up1.py` | Earlier iteration; retained for reference |

## Scope and limitations

The prototype specializes in Cisco IOS and CIS-style policy documents. Ambiguous controls and those requiring operational state or organizational evidence must remain under human review. AI suggestions are advisory only. Passing a subset of configuration checks does not establish certification, production readiness, or network security.

Related project: [intent-based compliance portfolio/demo](https://github.com/Bharathtammi/Intent-Based-Compliance-Policy-project-).

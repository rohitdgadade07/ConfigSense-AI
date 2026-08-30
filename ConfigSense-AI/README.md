# ConfigSense AI

AI-assisted Cisco configuration validation with human review.

## Run locally

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

## Streamlit Cloud

Push this folder to GitHub and select:

- Main file: `dashboard/app.py`

If you want real LLM diagnosis, add an `OPENAI_API_KEY` secret in Streamlit.
Without the key, the app still runs in deterministic/demo mode.

## Workflow

1. Upload a Cisco Packet Tracer `.pkt` project.
2. Enter the symptom and topology notes.
3. Paste Cisco `show` output/configuration evidence.
4. Run the deterministic Python rule checker.
5. Run the optional AI diagnosis.
6. Review the recommendation.
7. Accept, Edit, or Reject.
8. Apply the approved fix in Packet Tracer.
9. Verify connectivity/configuration.
10. Record the result.

## Important

A `.pkt` file is a Packet Tracer project format. This project accepts the file but
does not pretend to decode proprietary Packet Tracer internals. The evidence used
for diagnosis is the Cisco configuration and command output supplied by the user.

## Current dataset

`data/cases.csv` contains 30 starter case definitions. Add the corresponding real
`.pkt` labs and evidence files before claiming the cases are fully demonstrated.

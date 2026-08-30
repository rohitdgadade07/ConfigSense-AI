# Deploy ConfigSense AI

1. Extract the project.
2. Upload the whole `ConfigSense-AI-RUNNING` folder to GitHub.
3. In Streamlit Cloud choose the repository.
4. Set Main file path to:
   `dashboard/app.py`
5. Deploy.

The app works WITHOUT an API key using the deterministic demo/rule engine.

Optional AI:
- Add a Streamlit secret named `OPENAI_API_KEY`.
- Optionally add `OPENAI_MODEL`.

IMPORTANT:
The `.pkt` uploader accepts Packet Tracer files, but Packet Tracer's project format
is proprietary. The application does not claim to decode its internal topology.
For real diagnosis, supply Cisco CLI/show-command evidence. Use the included
"Load working VLAN demo" button to test the full workflow immediately.

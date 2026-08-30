from pathlib import Path


def collect_text_evidence(uploaded_text_files):
    """Read uploaded .txt/.cfg/.log evidence files."""
    combined = []
    for file in uploaded_text_files:
        combined.append(f"--- {file.name} ---\n{file.getvalue().decode('utf-8', errors='ignore')}")
    return "\n\n".join(combined)

# ConfigSense AI Diagnosis Prompt

Return JSON only:

{
  "root_cause": "...",
  "osi_layer": "...",
  "confidence": 0.0,
  "evidence": ["..."],
  "next_command": "...",
  "fix_steps": ["..."],
  "severity": "Low|Medium|High|Critical",
  "human_review_required": true
}

Rules:
1. Use only supplied evidence.
2. Never invent show-command output.
3. If evidence is insufficient, say so.
4. Every recommendation requires human review.
5. Prefer deterministic rule findings when they conflict with speculation.

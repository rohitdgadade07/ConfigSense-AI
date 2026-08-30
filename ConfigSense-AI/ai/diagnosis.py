
import json, os
try:
    from openai import OpenAI
except Exception:
    OpenAI=None
from .prompts import DIAGNOSIS_PROMPT

def _fallback(symptom,evidence,findings):
    if findings:
        f=findings[0]
        return {
            "root_cause":f["issue"],"osi_layer":f.get("osi_layer","Unknown"),
            "confidence":0.88,
            "evidence":[f["evidence"]],
            "next_command":f["next_command"],
            "fix_steps":[f["fix"]],
            "severity":f["severity"],"human_review_required":True
        }
    return {
        "root_cause":"No deterministic rule matched; more evidence is required.",
        "osi_layer":"Unknown","confidence":0.45,
        "evidence":["No current rule matched the supplied evidence."],
        "next_command":"show ip interface brief",
        "fix_steps":["Collect additional Cisco show-command output before changing configuration."],
        "severity":"Medium","human_review_required":True
    }

def diagnose(symptom,topology,evidence,findings):
    key=os.getenv("OPENAI_API_KEY")
    if not key or OpenAI is None:
        return _fallback(symptom,evidence,findings),"Demo/rule mode"

    client=OpenAI(api_key=key)
    payload={"symptom":symptom,"topology":topology,"evidence":evidence,"rule_findings":findings}
    response=client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),
        temperature=0,
        response_format={"type":"json_object"},
        messages=[
            {"role":"system","content":DIAGNOSIS_PROMPT},
            {"role":"user","content":json.dumps(payload)}
        ]
    )
    result=json.loads(response.choices[0].message.content)
    result["human_review_required"]=True
    return result,"OpenAI mode"

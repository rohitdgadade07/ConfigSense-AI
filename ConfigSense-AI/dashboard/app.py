
import sys
from pathlib import Path
import hashlib
import json
import os

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ai.diagnosis import diagnose
from rule_checker.checker import check_evidence

st.set_page_config(page_title="ConfigSense AI", page_icon="🔧", layout="wide")

if "reviews" not in st.session_state:
    st.session_state.reviews = []
if "result" not in st.session_state:
    st.session_state.result = None

st.markdown("""
<style>
.block-container {padding-top: 2rem;}
.hero {padding: 30px; border-radius: 20px; border: 1px solid #dbe3ef;
       background: linear-gradient(135deg,#eef2ff,#f8fafc); margin-bottom: 20px;}
.hero h1 {font-size: 44px; margin: 0;}
.hero p {font-size: 17px; color: #64748b;}
.badge {display:inline-block; padding:5px 10px; border-radius:999px;
        background:#e2e8f0; font-size:12px; font-weight:600;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🔧 ConfigSense AI")
    st.caption("Cisco configuration validation")
    page = st.radio("Pages",
                     ["Dashboard","Analyze Lab","Case Explorer","Human Review","Analytics","About"],
                     label_visibility="collapsed")
    st.divider()
    st.success("Python rule engine: ON")
    st.info("AI API: " + ("ON" if os.getenv("OPENAI_API_KEY") else "DEMO MODE"))

cases = pd.read_csv(ROOT/"data"/"cases.csv")

def demo_evidence():
    return """show vlan brief
VLAN 10 USERS active
VLAN 20 SERVERS active
Fa0/2 connected 20

show running-config
interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20

Expected host VLAN: 10
"""

if page == "Dashboard":
    st.markdown("""<div class="hero">
    <h1>🔧 ConfigSense AI</h1>
    <p>AI-assisted Cisco configuration validation with mandatory human review.</p>
    </div>""", unsafe_allow_html=True)

    a,b,c,d=st.columns(4)
    a.metric("Cases", len(cases))
    a.metric("Categories", cases["category"].nunique())
    a.metric("Reviews", len(st.session_state.reviews))
    accepted=sum(x["decision"]=="Accept" for x in st.session_state.reviews)
    d.metric("Human agreement", f"{accepted/len(st.session_state.reviews)*100:.0f}%" if st.session_state.reviews else "—")

    st.subheader("Workflow")
    cols=st.columns(5)
    for col,n,title,desc in zip(cols,range(1,6),
                                ["Upload","Evidence","Rules","AI","Human review"],
                                ["Packet Tracer lab","Cisco show output","Deterministic checks","Explain cause","Accept / Edit / Reject"]):
        with col:
            st.markdown(f"### {n}. {title}")
            st.caption(desc)

    st.subheader("Supported starter cases")
    st.dataframe(cases[["case_id","category","title","severity"]], use_container_width=True, hide_index=True)

elif page == "Analyze Lab":
    st.markdown("""<div class="hero">
    <h1>🔎 Analyze Lab</h1>
    <p>Upload a .pkt file and supply the evidence used for validation.</p>
    </div>""", unsafe_allow_html=True)

    pkt=st.file_uploader("Upload Cisco Packet Tracer .pkt", type=["pkt"])

    if pkt:
        raw=pkt.getvalue()
        st.success(f"Uploaded: {pkt.name}")
        x,y,z=st.columns(3)
        x.metric("File size", f"{len(raw)/1024:.1f} KB")
        y.metric("SHA-256", hashlib.sha256(raw).hexdigest()[:12]+"…")
        z.metric("Format", ".pkt")

    st.markdown("### Quick demo")
    if st.button("Load working VLAN demo"):
        st.session_state.demo_loaded=True
    if st.session_state.get("demo_loaded"):
        st.info("Demo evidence loaded. You can edit it before analysis.")

    symptom=st.text_area(
        "Symptom / expected behavior",
        value="PC connected to Fa0/2 should be in VLAN 10 but cannot communicate with VLAN 10 hosts."
        if st.session_state.get("demo_loaded") else "",
        height=90)
    topology=st.text_area(
        "Topology notes",
        value="PC1 -> SW1 Fa0/2. The host is expected to belong to VLAN 10."
        if st.session_state.get("demo_loaded") else "",
        height=70)
    evidence=st.text_area(
        "Cisco evidence",
        value=demo_evidence() if st.session_state.get("demo_loaded") else "",
        height=260,
        help="Paste output from Packet Tracer CLI such as show vlan brief, show running-config, show ip route.")

    if st.button("🚀 Analyze Configuration", type="primary", use_container_width=True):
        if not symptom.strip() and not evidence.strip():
            st.warning("Provide a symptom or Cisco evidence.")
        else:
            findings=check_evidence(evidence)
            result,mode=diagnose(symptom, topology, evidence, findings)
            st.session_state.result={"result":result,"findings":findings,"mode":mode,
                                     "pkt":pkt.name if pkt else "Demo / no .pkt"}

    if st.session_state.result:
        data=st.session_state.result
        r=data["result"]
        findings=data["findings"]
        st.divider()
        st.markdown("## 🤖 Diagnosis")
        st.caption(f"Mode: {data['mode']} | Lab: {data['pkt']}")

        if r["severity"] in ["Critical","High"]:
            st.error(f"**{r['severity']} — {r['root_cause']}**")
        else:
            st.warning(f"**{r['severity']} — {r['root_cause']}**")

        a,b,c=st.columns(3)
        a.metric("OSI layer",r.get("osi_layer","Unknown"))
        b.metric("Confidence",f"{float(r.get('confidence',0))*100:.0f}%")
        c.metric("Human review","REQUIRED")

        st.markdown("### Evidence used")
        for e in r.get("evidence",[]): st.write("•",e)

        st.markdown("### Next command")
        st.code(r.get("next_command","Collect more evidence."), language="text")

        st.markdown("### Fix recommendation")
        for step in r.get("fix_steps",[]): st.write("→",step)

        st.markdown("### 🐍 Independent rule checker")
        if findings:
            for f in findings:
                st.warning(f"**{f['rule_id']} — {f['issue']}**")
                st.caption(f"{f['evidence']} | Next: {f['next_command']}")
        else:
            st.success("No implemented deterministic rule matched the evidence.")

        st.markdown("### 👨‍💻 Human decision")
        decision=st.radio("Decision",["Accept","Edit","Reject"],horizontal=True)
        comment=st.text_area("Reviewer comment")
        if st.button("Save review"):
            st.session_state.reviews.append({
                "lab":data["pkt"],"decision":decision,
                "comment":comment,"root_cause":r.get("root_cause","")
            })
            st.success("Review saved.")

elif page == "Case Explorer":
    st.title("📋 Case Explorer")
    q=st.text_input("Search cases")
    cat=st.selectbox("Category",["All"]+sorted(cases.category.unique()))
    view=cases.copy()
    if q:
        mask=view.astype(str).apply(lambda s:s.str.contains(q,case=False,na=False)).any(axis=1)
        view=view[mask]
    if cat!="All": view=view[view.category==cat]
    st.dataframe(view,use_container_width=True,hide_index=True)

elif page == "Human Review":
    st.title("👨‍💻 Human Review Log")
    if st.session_state.reviews:
        st.dataframe(pd.DataFrame(st.session_state.reviews),use_container_width=True,hide_index=True)
    else:
        st.info("No reviews yet. Analyze a case first.")

elif page == "Analytics":
    st.title("📊 Analytics")
    st.subheader("Case categories")
    st.bar_chart(cases.category.value_counts())
    st.subheader("Severity")
    st.bar_chart(cases.severity.value_counts())
    if st.session_state.reviews:
        st.subheader("Human decisions")
        st.bar_chart(pd.DataFrame(st.session_state.reviews).decision.value_counts())

else:
    st.title("ℹ️ About ConfigSense AI")
    st.write("ConfigSense AI combines transparent Python rules with an optional LLM layer. "
             "A human must review every diagnosis before a fix is accepted.")
    st.warning(
        "Packet Tracer .pkt is a proprietary project format. This app accepts the upload "
        "and records it, but it does not claim to decode proprietary .pkt internals. "
        "Cisco CLI/show-command evidence is the source used for diagnosis."
    )
    st.code("streamlit run dashboard/app.py", language="bash")


# 🔧 ConfigSense AI
### AI-Assisted Cisco Network Configuration Troubleshooting with Human-in-the-Loop Validation

> **ConfigSense AI helps a network engineer move from _“Something is not working”_ to _“Here is the evidence, likely cause, next command, and proposed fix”_ — while keeping the final decision with the human.**

---

## 🌐 What is ConfigSense AI?

ConfigSense AI is a **network troubleshooting assistant for Cisco-style labs and Packet Tracer scenarios**.

Junior engineers often know individual Cisco commands but struggle to connect:

**Symptom → Evidence → Root Cause → Fix**

ConfigSense AI bridges that gap by combining:

- 🖥️ **Packet Tracer lab context**
- 📋 **Cisco `show` command evidence**
- 🐍 **Deterministic Python rule checks**
- 🤖 **AI-assisted diagnosis**
- 👨‍💻 **Mandatory human review**
- ✅ **Fix + verification workflow**

The system is designed as an **assistant, not an autonomous network operator**.

---

# 🎯 The Core Problem

Imagine this situation:

```text
PC gets an IP address
        ↓
PC can ping its gateway
        ↓
PC cannot reach the server
        ↓
       WHY?
```

Possible causes could include:

```text
VLAN?
Routing?
ACL?
DHCP?
DNS?
NAT?
Interface?
Gateway?
Trunk?
```

A beginner may start changing commands randomly.

ConfigSense AI instead follows an evidence-driven workflow.

---

# 🚀 Application Flow

```text
┌───────────────────────────┐
│   1. PACKET TRACER LAB    │
│                           │
│      Upload .pkt          │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│   2. DESCRIBE SYMPTOM     │
│                           │
│ "PC cannot reach server"  │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│   3. COLLECT EVIDENCE     │
│                           │
│ show vlan brief           │
│ show ip route             │
│ show interfaces trunk     │
│ show running-config       │
│ show ip interface brief   │
└─────────────┬─────────────┘
              │
              ▼
       ┌───────────────┐
       │ PYTHON RULE   │
       │    ENGINE     │
       └───────┬───────┘
               │
       Independent checks
               │
               ▼
┌───────────────────────────┐
│     4. CONFIGSENSE AI     │
│                           │
│ Root Cause                │
│ OSI Layer                │
│ Confidence               │
│ Evidence                  │
│ Next Command              │
│ Fix Steps                 │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│   5. HUMAN REVIEW         │
│                           │
│   ✅ ACCEPT               │
│   ✏️ EDIT                 │
│   ❌ REJECT               │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│    6. APPLY APPROVED FIX  │
│                           │
│ Human makes the change    │
│ in Packet Tracer/Cisco    │
└─────────────┬─────────────┘
              │
              ▼
┌───────────────────────────┐
│      7. VERIFY            │
│                           │
│ Re-run show commands      │
│ Test ping/connectivity    │
│ Confirm expected state    │
└───────────────────────────┘
```

---

# 🏗️ System Architecture

The project has **five important layers**:

```text
                    CONFIGSENSE AI
                         │
       ┌─────────────────┼─────────────────┐
       │                 │                 │
       ▼                 ▼                 ▼
  DATA / CASES       EVIDENCE          PACKET TRACER
       │                 │                 │
       └─────────────────┼─────────────────┘
                         ▼
               ┌───────────────────┐
               │  RULE ENGINE 🐍   │
               │                   │
               │ Deterministic     │
               │ validation        │
               └─────────┬─────────┘
                         │
                         ▼
               ┌───────────────────┐
               │    AI ENGINE 🤖   │
               │                   │
               │ Diagnosis         │
               │ Explanation       │
               │ Next steps        │
               └─────────┬─────────┘
                         │
                         ▼
               ┌───────────────────┐
               │ HUMAN REVIEW 👨‍💻 │
               │                   │
               │ Accept / Edit /   │
               │ Reject            │
               └─────────┬─────────┘
                         │
                         ▼
               ┌───────────────────┐
               │ VERIFICATION ✅    │
               │                   │
               │ Fix → Test →      │
               │ Confirm           │
               └───────────────────┘
```

### Why two intelligence layers?

ConfigSense does **not** rely only on an LLM.

```text
              Cisco Evidence
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
   Python Rule Engine      AI Engine
   ────────────────       ───────────
   "Is there a known       "What does
    configuration          this evidence
    mistake?"              probably mean?"
          │                   │
          └─────────┬─────────┘
                    ▼
              Human Reviewer
                    │
          Final engineering decision
```

The Python layer provides **transparent, deterministic checks**.

The AI layer provides **reasoning, explanation, prioritization, and next-step suggestions**.

The human remains responsible for the final network change.

---

# 📂 Project Architecture

```text
ConfigSense-AI/
│
├── 🤖 ai/
│   ├── diagnosis.py
│   └── prompts.py
│
│       AI diagnosis and structured prompt logic
│
├── 🖥️ dashboard/
│   └── app.py
│
│       Main Streamlit application
│
├── 📊 data/
│   ├── cases.csv
│   ├── findings.csv
│   └── reviews.csv
│
│       Troubleshooting cases, rule findings and
│       human-review records
│
├── 🧪 evidence/
│
│       Cisco command/configuration evidence
│
├── 📡 packet_tracer/
│
│       Packet Tracer lab files (.pkt)
│
├── 🧠 prompts/
│   ├── diagnose_prompt.md
│   └── review_prompt.md
│
│       AI behavior and review instructions
│
├── 📈 results/
│
│       Analysis/result artifacts
│
├── 🐍 rule_checker/
│   └── checker.py
│
│       Deterministic network configuration checks
│
├── ⚙️ src/
│   └── analytics.py
│
│       Supporting application logic
│
├── 🧪 tests/
│   └── test_rules.py
│
│       Rule-engine tests
│
├── evidence_extractor.py
│
├── requirements.txt
│
└── README.md
```

---

# 🔍 What Does the Rule Engine Check?

The deterministic checker is intentionally separate from the AI.

Current starter checks include examples such as:

| Rule | What it looks for |
|---|---|
| `IFACE-001` | Administratively down interface |
| `VLAN-001` | Possible access VLAN mismatch |
| `VLAN-002` | VLAN restricted/not allowed on trunk |
| `ROUTE-001` | Possible missing route |
| `IP-001` | Duplicate IP indication |
| `GW-001` | Gateway mismatch indication |
| `ACL-001` | ACL deny rule that may block traffic |

The rule engine can be expanded with additional checks for:

- DHCP
- DNS
- NAT
- OSPF
- Static routing
- Inter-VLAN routing
- Port security
- Subnet masks
- Interface status
- Trunk configuration

---

# 🤖 AI Diagnosis Output

ConfigSense AI uses a structured diagnosis format rather than an open-ended answer.

Example:

```json
{
  "root_cause": "Incorrect access VLAN assignment",
  "osi_layer": "Layer 2",
  "confidence": 0.88,
  "evidence": [
    "Fa0/2 is configured for VLAN 20 while the expected host VLAN is VLAN 10."
  ],
  "next_command": "show vlan brief",
  "fix_steps": [
    "Verify the intended VLAN and assign the access port to VLAN 10 if approved."
  ],
  "severity": "Medium",
  "human_review_required": true
}
```

This makes the AI output:

**Structured → explainable → reviewable → testable**

---

# 👨‍💻 Human-in-the-Loop

This is one of the most important parts of the project.

ConfigSense AI **does not automatically apply network changes**.

Every diagnosis goes through:

```text
AI Recommendation
       │
       ▼
┌─────────────────────┐
│   HUMAN REVIEW      │
├─────────────────────┤
│ ✅ ACCEPT           │
│ ✏️ EDIT             │
│ ❌ REJECT           │
└──────────┬──────────┘
           │
           ▼
    Approved decision
           │
           ▼
      Apply + Verify
```

This creates a responsible AI workflow suitable for network troubleshooting labs.

---

# 🧪 Example Troubleshooting Case

### Problem

```text
PC1 should belong to VLAN 10.

PC1 is connected to Fa0/2.

PC1 cannot communicate with VLAN 10 hosts.
```

### Evidence

```text
show running-config

interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20
```

### Rule Engine

```text
VLAN-001
Possible incorrect access VLAN assignment

Expected: VLAN 10
Configured: VLAN 20
```

### AI

```text
Likely root cause:
Incorrect access VLAN assignment

OSI:
Layer 2

Next:
show vlan brief

Fix:
Verify the approved VLAN and correct the
access-port assignment if confirmed.
```

### Human

```text
☑ Accept
```

### Verification

```text
Re-check VLAN assignment
        ↓
Test connectivity
        ↓
       ✅
```

---

# 🖥️ Dashboard Modules

The Streamlit application contains:

### 📊 Dashboard
High-level project statistics and workflow.

### 🔎 Analyze Lab
Upload a `.pkt`, enter the symptom, provide Cisco evidence, and run analysis.

### 📋 Case Explorer
Browse and search the troubleshooting case dataset.

### 👨‍💻 Human Review
Review and record AI decisions.

### 📈 Analytics
Visualize case categories, severity and human decisions.

### ℹ️ About
Project explanation and deployment information.

---

# 📦 Dataset

The starter dataset contains **30 Cisco troubleshooting case definitions** covering areas such as:

```text
VLAN
Trunking
IP Addressing
Gateway
Interfaces
Routing
OSPF
DHCP
DNS
ACL
NAT
Switchport
Port Security
Inter-VLAN Routing
Combined faults
```

For a formal project submission, each scenario should be backed by its corresponding Packet Tracer lab and actual command evidence.

---

# ⚙️ Local Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ConfigSense-AI.git
cd ConfigSense-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
streamlit run dashboard/app.py
```

---

# ☁️ Streamlit Deployment

The application is designed for Streamlit Community Cloud.

Use:

```text
Repository: YOUR_USERNAME/ConfigSense-AI
Branch: main
Main file: dashboard/app.py
```

The dependency file is:

```text
requirements.txt
```

---

# 🔐 Optional AI API

The application can run in **Demo/Rule mode** without an AI API key.

For live AI diagnosis, configure the appropriate API key as a **Streamlit secret**.

Never commit API keys to GitHub.

---

# ⚠️ Important Packet Tracer Note

The `.pkt` upload is treated as a **lab artifact**.

Packet Tracer project files use a proprietary format, so this starter project does **not** claim to decode arbitrary internal `.pkt` topology/configuration data.

The diagnosis is based on supplied Cisco evidence such as:

```text
show ip interface brief
show vlan brief
show interfaces trunk
show ip route
show access-lists
show running-config
```

This keeps the project technically honest and makes the evidence used by the AI visible to the reviewer.

---

# 🎥 Suggested Demo Story

For a project presentation, demonstrate one intentionally broken network:

```text
① Build working Cisco network
        ↓
② Verify connectivity
        ↓
③ Intentionally introduce fault
        ↓
④ Observe failure
        ↓
⑤ Collect Cisco show output
        ↓
⑥ Run ConfigSense AI
        ↓
⑦ Python independently checks evidence
        ↓
⑧ AI explains likely cause
        ↓
⑨ Human reviews recommendation
        ↓
⑩ Apply approved correction
        ↓
⑪ Re-run commands
        ↓
⑫ Verify connectivity restored
```

### The key message:

> **AI assists the engineer. It does not replace the engineer.**

---

# 🧭 Future Roadmap

```text
CURRENT
│
├── Streamlit dashboard
├── 30 starter cases
├── Rule engine
├── AI integration point
├── Human review
└── Analytics
        │
        ▼
NEXT
│
├── Real .pkt lab collection
├── More Cisco evidence parsers
├── Expanded rule library
├── Persistent database
├── Automated report generation
├── AI vs human agreement metrics
└── Verification history
        │
        ▼
ADVANCED
│
├── Topology visualization
├── Configuration diff
├── Multi-device diagnosis
├── Retrieval-augmented case knowledge
├── Lab replay / verification
└── Network change simulation
```

---

# 🏆 Project Philosophy

ConfigSense AI follows three principles:

### 1. Evidence First

```text
No evidence
    ↓
No confident diagnosis
```

### 2. AI Assists

```text
AI suggests
    ↓
AI explains
    ↓
AI does NOT decide
```

### 3. Human Controls the Change

```text
Diagnosis
    ↓
Human review
    ↓
Approved fix
    ↓
Verification
```

---

## 🔧 ConfigSense AI

**From network symptoms to evidence-backed troubleshooting — with the engineer always in control.**


def check_evidence(evidence: str):
    text=evidence.lower()
    findings=[]

    def add(rule_id, category, severity, issue, layer, ev, cmd, fix):
        findings.append({"rule_id":rule_id,"category":category,"severity":severity,
                         "issue":issue,"osi_layer":layer,"evidence":ev,
                         "next_command":cmd,"fix":fix})

    if "administratively down" in text:
        add("IFACE-001","Interface","High","Interface is administratively down",
            "Layer 2","The evidence contains 'administratively down'.",
            "show ip interface brief",
            "Enter the affected interface and use no shutdown if it should be active.")

    if "switchport access vlan 20" in text and ("expected host vlan: 10" in text or "vlan 10" in text):
        add("VLAN-001","VLAN","Medium","Possible incorrect access VLAN assignment",
            "Layer 2","The access port is configured for VLAN 20 while the expected host VLAN is VLAN 10.",
            "show vlan brief",
            "Verify the intended VLAN and assign the access port to VLAN 10 if that is the approved design.")

    if "trunk" in text and "not allowed" in text:
        add("VLAN-002","Trunk","High","Possible trunk VLAN restriction/mismatch",
            "Layer 2","The evidence indicates a VLAN is not allowed on a trunk.",
            "show interfaces trunk",
            "Verify the allowed VLAN list and add the required VLAN if appropriate.")

    if "no route" in text or "network unreachable" in text:
        add("ROUTE-001","Routing","High","Possible missing route",
            "Layer 3","The evidence reports no route or an unreachable network.",
            "show ip route",
            "Verify the routing table and configure the required route if confirmed.")

    if "duplicate ip" in text:
        add("IP-001","IP Addressing","High","Duplicate IP address detected",
            "Layer 3","The evidence explicitly indicates a duplicate IP.",
            "show ip arp",
            "Identify the duplicate host and assign unique IP addresses.")

    if "gateway mismatch" in text or "wrong default gateway" in text:
        add("GW-001","Gateway","High","Default gateway mismatch",
            "Layer 3","The evidence indicates an incorrect default gateway.",
            "show running-config",
            "Correct the gateway to the approved address.")

    if "access-list" in text and "deny" in text:
        add("ACL-001","ACL","High","ACL contains a deny rule that may block required traffic",
            "Layer 3/4","A deny statement is present in the supplied ACL evidence.",
            "show access-lists",
            "Verify ACL order, source, destination and direction before modifying it.")

    return findings

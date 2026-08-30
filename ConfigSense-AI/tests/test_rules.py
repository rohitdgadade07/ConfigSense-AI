from rule_checker.checker import check_evidence

def test_interface_down():
    findings = check_evidence("FastEthernet0/1 is administratively down")
    assert any(x["rule_id"] == "IFACE-001" for x in findings)

def test_acl_deny():
    findings = check_evidence("show access-lists\n10 deny ip any any")
    assert any(x["rule_id"] == "ACL-001" for x in findings)

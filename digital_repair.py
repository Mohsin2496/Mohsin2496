"""Isolate a mobile service fault using anonymized test outcomes. Python 3."""
def next_step(sim_in_test_phone, test_sim_in_phone, area_outage=False):
    # Both control components are known to work before testing.
    if area_outage:
        return "Track area outage and repeat tests after restoration"
    if sim_in_test_phone and not test_sim_in_phone:
        return "Inspect handset settings and SIM slot"
    if test_sim_in_phone and not sim_in_test_phone:
        return "Check line provisioning and SIM status with carrier"
    if not test_sim_in_phone and not sim_in_test_phone:
        return "Inconclusive: verify controls and escalate with test results"
    return "Retest original pairing and reproduce the reported fault"


if __name__ == "__main__":
    cases = [
        ((True, False), "Inspect handset"),
        ((False, True), "Check line"),
        ((False, False), "Inconclusive"),
        ((True, True), "Retest original"),
        ((False, False, True), "Track area"),
    ]
    for results, expected in cases:
        decision = next_step(*results)
        assert decision.startswith(expected)
        print(results, decision)

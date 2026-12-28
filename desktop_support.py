"""Triage a synthetic Outlook sync report. Run with Python 3, no dependencies."""
def triage(network, webmail, desktop, retest):
    if not network:
        return "Check connectivity and DNS before changing Outlook"
    if not webmail:
        return "Check service health and account access"
    if not desktop:
        return "Check offline mode, sync settings and the Outlook profile"
    if not retest:
        return "Keep open until a fresh message sends and arrives"
    return "Verified by send and receive test"


if __name__ == "__main__":
    cases = [
        ((False, False, False, False), "Check connectivity"),
        ((True, False, False, False), "Check service"),
        ((True, True, False, False), "Check offline mode"),
        ((True, True, True, False), "Keep open"),
        ((True, True, True, True), "Verified"),
    ]
    for signals, expected in cases:
        action = triage(*signals)
        assert action.startswith(expected)
        print(signals, action)

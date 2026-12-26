"""Check which tool the agent picks, and with what argument."""

from agent import app

# question, expected tool, expected word in the argument
TESTS = [
    ("The projector in my room is broken", "create_ticket", "projector"),
    ("I am sick, what should I do?", "search_handbook", "sick"),
    ("Who do I contact for IT?", "find_contact", "it"),
    ("What is for lunch today?", None, ""),
    ("The wifi is down", "create_ticket", "wifi"),
    ("Who can pick up a student?", "search_handbook", "pickup"),
    ("How do I reach the nurse?", "find_contact", "nurse"),
    ("What is the weather today?", None, ""),
]

passed = 0
for question, expected, word in TESTS:
    result = app.invoke({"messages": [("user", question)]})
    calls = [c for m in result["messages"] for c in getattr(m, "tool_calls", [])]
    tool = calls[0]["name"] if calls else None
    args = " ".join(str(v) for v in calls[0]["args"].values()) if calls else ""
    ok = tool == expected and word in args.lower()
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'} | {question} -> {tool} {args}")

print(f"Passed {passed} of {len(TESTS)}")

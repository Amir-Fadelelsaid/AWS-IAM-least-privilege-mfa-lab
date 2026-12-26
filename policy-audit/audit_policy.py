"""Offline IAM policy review heuristics, not an AWS authorization simulator."""
import argparse
import json

def audit(policy):
    statements = policy.get("Statement", [])
    if isinstance(statements, dict):
        statements = [statements]
    findings = []
    for i, statement in enumerate(statements):
        if statement.get("Effect") != "Allow":
            continue
        for field in ("Action", "Resource"):
            values = statement.get(field, [])
            if isinstance(values, str):
                values = [values]
            if any("*" in value or "?" in value for value in values):
                findings.append({"statement": i, "finding": "wildcard-" + field.lower()})
        for field in ("NotAction", "NotResource"):
            if field in statement:
                findings.append({"statement": i, "finding": "review-" + field.lower()})
    return findings

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", help="Local IAM policy JSON")
    args = parser.parse_args()
    with open(args.policy, encoding="utf-8") as source:
        print(json.dumps(audit(json.load(source)), indent=2))

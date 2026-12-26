# AWS IAM access review

**Can a user with read access grant themselves more permissions?** In this lab, AWS denied the attempt to attach an additional policy to `cloud-security-user`.

## Evidence

| Check | Observation | Lab record |
| --- | --- | --- |
| Account baseline | Reviewed root MFA and access key status | [Dashboard](AWS%20IAM%20Dashboard%20Overview.png) |
| Identity | Created a dedicated IAM user | [User creation](AWS-IAM-User-Creation-ReadOnly.png) |
| Permissions | Reviewed group-based ReadOnlyAccess and password self-management | [Permissions](AWS%20IAM%20User%20Least%20Privilege%20Permissions.png) |
| Authorization | The policy attachment attempt failed | [Denied action](AWS%20IAM%20Least%20Privilege%20Blocked.png) |
| Authentication | Assigned an MFA device to the user | [MFA enrollment](AWS%20IAM%20MFA%20enabled%20final.png) |

## What the test establishes

The denial answers one specific question about this identity at the time of the test. ReadOnlyAccess still covers many services. A narrower design would list the resources the user needs to inspect, grant only the required read operations and repeat both an allowed read and a denied change.

MFA enrollment is a separate control. To verify enforcement, record the sign-in challenge in a fresh session and check the applicable policy for other access paths.

## Audit follow-up

For a repeat test, correlate the test time and principal with CloudTrail management events. Record the event name, target resource, error code and request ID. Redact identifiers before sharing a report.

## Automated policy review

The [Python policy audit](policy-audit/audit_policy.py) flags wildcard actions and resources in Allow statements, plus NotAction and NotResource for manual review. It requires no AWS credentials or external dependencies.

```sh
python3 policy-audit/audit_policy.py policy-audit/example.json
python3 -m unittest discover -s policy-audit -v
```

The synthetic example is expected to produce two findings. [Six regression tests](policy-audit/test_audit_policy.py) cover broad and scoped grants, Deny statements, partial wildcards, NotAction and empty policies. [GitHub Actions validation](https://github.com/Amir-Fadelelsaid/AWS-IAM-least-privilege-mfa-lab/actions/workflows/policy-audit.yml) records execution.

This is a review heuristic, not an effective-permissions evaluator. Wildcards can be necessary for some AWS operations; conditions, resource policies, boundaries, SCPs and MFA enforcement are not evaluated. No findings does not imply a secure policy. Use AWS IAM Access Analyzer and authorized live tests for further validation.

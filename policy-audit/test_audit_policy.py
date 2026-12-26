import unittest
from audit_policy import audit

class PolicyTests(unittest.TestCase):
    def test_admin(self):
        self.assertEqual(len(audit({"Statement":{"Effect":"Allow","Action":"*","Resource":"*"}})), 2)
    def test_scoped(self):
        self.assertEqual(audit({"Statement":[{"Effect":"Allow","Action":"s3:GetObject","Resource":"arn:aws:s3:::example-bucket/report.txt"}]}), [])
    def test_deny(self):
        self.assertEqual(audit({"Statement":{"Effect":"Deny","Action":"*","Resource":"*"}}), [])
    def test_service_wildcard(self):
        self.assertEqual(audit({"Statement":{"Effect":"Allow","Action":["s3:Get*"],"Resource":"arn:aws:s3:::example-bucket/report.txt"}})[0]["finding"], "wildcard-action")
    def test_not_action(self):
        self.assertEqual(audit({"Statement":{"Effect":"Allow","NotAction":"iam:*","Resource":"*"}})[1]["finding"], "review-notaction")
    def test_empty(self):
        self.assertEqual(audit({}), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)

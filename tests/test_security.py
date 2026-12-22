import hashlib
import hmac
import os
import unittest

os.environ.setdefault("VERIFY_TOKEN", "test-verification-token")
os.environ.setdefault("META_APP_SECRET", "test-meta-app-secret")

import app as marist_app
from app import app, verify_meta_signature, build_hire_reply


class MetaSignatureTests(unittest.TestCase):
    def test_accepts_valid_signature(self):
        body = b'{"object":"whatsapp_business_account"}'
        secret = "unit-test-secret"
        digest = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
        self.assertTrue(verify_meta_signature(body, "sha256=" + digest, secret))

    def test_rejects_invalid_signature(self):
        self.assertFalse(verify_meta_signature(b"payload", "sha256=invalid", "secret"))

    def test_rejects_missing_secret_or_header(self):
        self.assertFalse(verify_meta_signature(b"payload", "", "secret"))
        self.assertFalse(verify_meta_signature(b"payload", "sha256=abc", ""))

    def test_webhook_rejects_unsigned_post(self):
        client = app.test_client()
        response = client.post("/webhook", json={"entry": []})
        self.assertEqual(response.status_code, 401)

    def test_health_endpoint(self):
        response = app.test_client().get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

    def test_hire_reply_uses_configured_operator_contact(self):
        original = marist_app.MARIA_NUMBER
        try:
            marist_app.MARIA_NUMBER = "923001234567"
            self.assertIn("wa.me/923001234567", build_hire_reply())
            self.assertNotIn("wa.me/923153205484", build_hire_reply())
            marist_app.MARIA_NUMBER = ""
            self.assertIn("www.imadi.tech/contact/", build_hire_reply())
        finally:
            marist_app.MARIA_NUMBER = original

    def test_webhook_verification_challenge(self):
        client = app.test_client()
        response = client.get(
            "/webhook",
            query_string={
                "hub.mode": "subscribe",
                "hub.verify_token": "test-verification-token",
                "hub.challenge": "challenge-value",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "challenge-value")


if __name__ == "__main__":
    unittest.main()

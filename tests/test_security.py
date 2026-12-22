import hashlib
import hmac
import os
import unittest

os.environ.setdefault("VERIFY_TOKEN", "test-verification-token")
os.environ.setdefault("META_APP_SECRET", "test-meta-app-secret")

from app import app, verify_meta_signature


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

import unittest

from pyrage import pq, IdentityError, RecipientError


class TestIdentity(unittest.TestCase):
    def test_generate(self):
        identity = pq.Identity.generate()
        self.assertIsInstance(identity, pq.Identity)
        self.assertTrue(str(identity).startswith("AGE-SECRET-KEY-PQ-1"))

        recipient = identity.to_public()
        self.assertTrue(str(recipient).startswith("age1pq1"))

    def test_from_str(self):
        generated = pq.Identity.generate()
        parsed = pq.Identity.from_str(str(generated))
        self.assertIsInstance(parsed, pq.Identity)
        self.assertEqual(str(parsed), str(generated))

    def test_from_str_invalid(self):
        with self.assertRaisesRegex(IdentityError, "invalid Bech32 encoding"):
            pq.Identity.from_str("BAD-PREFIX")


class TestRecipient(unittest.TestCase):
    def test_from_str(self):
        recipient = str(pq.Identity.generate().to_public())
        parsed = pq.Recipient.from_str(recipient)
        self.assertIsInstance(parsed, pq.Recipient)
        self.assertEqual(str(parsed), recipient)

    def test_from_str_invalid(self):
        with self.assertRaisesRegex(RecipientError, "invalid Bech32 encoding"):
            pq.Recipient.from_str("badprefix")


if __name__ == "__main__":
    unittest.main()

import unittest
import warnings

from parameterized import parameterized

from pyrage import ssh, tag, x25519

from .utils import age_recipient, ssh_keypair

# Mirrors age 0.13's `#[deprecated]` classic (non-PQ) APIs.
with warnings.catch_warnings():
    warnings.simplefilter("ignore", DeprecationWarning)
    _IDENTITY = str(x25519.Identity.generate())
    _RECIPIENT = str(x25519.Identity.from_str(_IDENTITY).to_public())


class TestDeprecation(unittest.TestCase):
    @parameterized.expand(
        [
            ("x25519_generate", x25519.Identity.generate, "pyrage.pq"),
            (
                "x25519_to_public",
                lambda: x25519.Identity.from_str(_IDENTITY).to_public(),
                "pyrage.pq",
            ),
            (
                "x25519_recipient",
                lambda: x25519.Recipient.from_str(_RECIPIENT),
                "pyrage.pq",
            ),
            (
                "ssh_recipient",
                lambda: ssh.Recipient.from_str(ssh_keypair("ed25519")[0]),
                "pyrage.pq",
            ),
            (
                "tag_recipient",
                lambda: tag.Recipient.from_str(age_recipient("tag")),
                "pyrage.tagpq",
            ),
        ]
    )
    def test_warns(self, _name, fn, replacement):
        with self.assertWarnsRegex(DeprecationWarning, replacement) as cm:
            fn()
        self.assertEqual(cm.filename, __file__)

    def test_not_deprecated(self):
        # age 0.13 keeps decryption with existing identities undeprecated.
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            x25519.Identity.from_str(_IDENTITY)
            ssh.Identity.from_buffer(ssh_keypair("ed25519")[1].encode())

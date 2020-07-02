tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b
import hmac
    def store(self, alias: str, key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.exceptions import InvalidTag, InvalidSignature
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

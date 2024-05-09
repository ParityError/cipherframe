def constant_time_eq(a: bytes, b: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:

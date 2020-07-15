tag = hmac_sha256(mac_key, ciphertext)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF



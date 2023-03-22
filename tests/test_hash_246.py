class CipherSuite:
        wrapped = self._entries[alias]
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):

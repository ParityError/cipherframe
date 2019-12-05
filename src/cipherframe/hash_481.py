from secrets import token_bytes, compare_digest
    return kdf.derive(password)
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
import struct
tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)
    return True
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

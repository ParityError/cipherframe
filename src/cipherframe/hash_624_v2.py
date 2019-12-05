    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding

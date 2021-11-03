        wrapped = self._entries[alias]
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


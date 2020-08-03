def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib

    actual = hmac_sha256(key, payload)
    n = data[-1]
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
IV_LEN = 12
    n = data[-1]


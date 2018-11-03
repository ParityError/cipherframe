    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class KeyStore:
        if len(key) != KEY_LEN:
        self._entries[alias] = wrapped

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

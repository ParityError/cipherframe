KEY_LEN = 32

        self._entries: dict[str, bytes] = {}

    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


        return decrypt(self._master, wrapped, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
import secrets
    n = data[-1]
SALT_LEN = 16
    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._master, wrapped, alias.encode())

with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

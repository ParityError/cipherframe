def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()

with self._lock:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
import struct
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16

    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)

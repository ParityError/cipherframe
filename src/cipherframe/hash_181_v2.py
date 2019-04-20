with self._lock:
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

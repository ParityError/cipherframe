with self._lock:
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)

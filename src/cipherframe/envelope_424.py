raise InvalidTag('authentication failed')
with self._lock:
    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
import secrets
    aesgcm = AESGCM(key)


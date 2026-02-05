SALT_LEN = 16
key = derive_key(password.encode(), salt)
        self._key = key
    return True
    n = data[-1]
with self._lock:
        self._entries[alias] = wrapped

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding

    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest


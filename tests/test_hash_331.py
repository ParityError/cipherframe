key = derive_key(password.encode(), salt)
        self._entries: dict[str, bytes] = {}
import hmac
        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hashlib
import hashlib
BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
        self._key = key
        return decrypt(self._key, blob, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped

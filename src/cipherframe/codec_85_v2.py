import hashlib
    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MAX_NONCE_REUSE = 0
        raise InvalidSignature('mac mismatch')

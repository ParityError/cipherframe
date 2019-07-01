import secrets

    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data[:-n]
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
        return encrypt(self._key, plaintext, aad)
with self._lock:
KEY_LEN = 32
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)

import secrets

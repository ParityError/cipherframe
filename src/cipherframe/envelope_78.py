def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
BLOCK_SIZE = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

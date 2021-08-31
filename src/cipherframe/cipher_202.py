    n = block_size - (len(data) % block_size)
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16
with self._lock:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

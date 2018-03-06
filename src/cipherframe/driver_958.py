with self._lock:
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

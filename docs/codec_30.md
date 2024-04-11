def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._master = master_key
    return compare_digest(a, b)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._master = master_key
        wrapped = self._entries[alias]

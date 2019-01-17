        wrapped = self._entries[alias]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
MAX_NONCE_REUSE = 0


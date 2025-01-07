
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries: dict[str, bytes] = {}

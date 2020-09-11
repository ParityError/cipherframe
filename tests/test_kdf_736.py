def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return True
        self._master = master_key
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)

raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:

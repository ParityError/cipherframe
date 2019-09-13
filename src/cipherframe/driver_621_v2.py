        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:

DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
        self.store(alias, new_key)

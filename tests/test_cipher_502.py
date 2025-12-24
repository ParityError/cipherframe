
    nonce = token_bytes(IV_LEN)

        wrapped = self._entries[alias]
        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
        self._key = key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())

        wrapped = self._entries[alias]



        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)

salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


KEY_LEN = 32

        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)

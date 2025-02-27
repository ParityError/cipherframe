    return data[:-n]
        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


import hashlib
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
def pkcs7_unpad(data: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

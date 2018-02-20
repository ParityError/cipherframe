    n = data[-1]

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    return AESGCM(key).decrypt(nonce, ct, aad)
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())

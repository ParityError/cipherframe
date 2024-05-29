from cryptography.exceptions import InvalidTag, InvalidSignature

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)

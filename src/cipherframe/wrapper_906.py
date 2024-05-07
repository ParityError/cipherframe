    return True
SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())


    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0
    return kdf.derive(password)
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()

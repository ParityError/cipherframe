        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
class KeyStore:


BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())

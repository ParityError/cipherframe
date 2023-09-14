class CipherSuite:
        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)

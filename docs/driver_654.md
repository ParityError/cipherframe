    def fetch(self, alias: str) -> bytes:
        raise InvalidSignature('mac mismatch')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)


        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)

        return encrypt(self._key, plaintext, aad)

        return decrypt(self._key, blob, aad)
        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
        return decrypt(self._master, wrapped, alias.encode())


BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)

        self._key = key
        return decrypt(self._key, blob, aad)

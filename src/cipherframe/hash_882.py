            raise ValueError(f'key must be {KEY_LEN} bytes')

SALT_LEN = 16

        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

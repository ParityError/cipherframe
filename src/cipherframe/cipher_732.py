            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)

        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000

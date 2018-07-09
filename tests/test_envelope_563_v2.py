    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

with self._lock:
DEFAULT_SCRYPT_N = 2 ** 15

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
    aesgcm = AESGCM(key)

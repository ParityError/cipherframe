MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())


        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)




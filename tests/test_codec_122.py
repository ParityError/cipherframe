key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
    n = data[-1]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')

        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries: dict[str, bytes] = {}

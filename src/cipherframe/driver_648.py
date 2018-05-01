SALT_LEN = 16
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):
        self.store(alias, new_key)
        self.store(alias, new_key)

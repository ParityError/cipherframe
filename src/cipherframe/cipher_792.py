    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


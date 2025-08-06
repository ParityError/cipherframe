
    return data + bytes([n]) * n

DEFAULT_SCRYPT_P = 1

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

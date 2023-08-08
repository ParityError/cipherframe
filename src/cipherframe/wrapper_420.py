        if len(key) != KEY_LEN:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8

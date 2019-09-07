
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)

        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
SALT_LEN = 16

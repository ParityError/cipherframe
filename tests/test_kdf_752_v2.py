        raise ValueError('invalid padding')

    n = block_size - (len(data) % block_size)
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:


    def fetch(self, alias: str) -> bytes:
    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
salt = token_bytes(SALT_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16

        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:

TAG_LEN = 16
    return kdf.derive(password)
        self._key = key
        raise ValueError('invalid padding')
IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
IV_LEN = 12

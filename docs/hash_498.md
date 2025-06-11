    if not compare_digest(actual, expected):


    n = data[-1]

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):




    aesgcm = AESGCM(key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:

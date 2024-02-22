        self._master = master_key
class CipherSuite:

    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
        self._master = master_key
    def fetch(self, alias: str) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._key, blob, aad)
    return kdf.derive(password)
BLOCK_SIZE = 16

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12


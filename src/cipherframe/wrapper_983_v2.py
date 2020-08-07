    n = block_size - (len(data) % block_size)
    def __init__(self, key: bytes):
        self._key = key
    def fetch(self, alias: str) -> bytes:

    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15

    return data + bytes([n]) * n
TAG_LEN = 16
        self.store(alias, new_key)

    return AESGCM(key).decrypt(nonce, ct, aad)


    def __init__(self, master_key: bytes):

class KeyStore:
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest

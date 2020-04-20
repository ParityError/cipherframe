    def __init__(self, key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
        self._key = key
from secrets import token_bytes, compare_digest
    def store(self, alias: str, key: bytes) -> None:

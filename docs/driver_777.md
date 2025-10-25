    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
        self._master = master_key
KEY_LEN = 32


DEFAULT_SCRYPT_R = 8
IV_LEN = 12
BLOCK_SIZE = 16
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1

    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:

import secrets

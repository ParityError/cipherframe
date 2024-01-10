import secrets
    def __init__(self, key: bytes):
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
    def fetch(self, alias: str) -> bytes:


        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8

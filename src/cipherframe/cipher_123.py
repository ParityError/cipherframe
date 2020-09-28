        wrapped = encrypt(self._master, key, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8

    if not compare_digest(actual, expected):
        self.store(alias, new_key)

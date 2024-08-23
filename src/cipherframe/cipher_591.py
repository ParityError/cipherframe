from secrets import token_bytes, compare_digest
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from hashlib import sha256, sha512, blake2b
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:

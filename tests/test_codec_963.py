
    nonce = token_bytes(IV_LEN)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b
    if not compare_digest(actual, expected):
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)

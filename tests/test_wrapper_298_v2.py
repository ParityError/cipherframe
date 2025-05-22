    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:

salt = token_bytes(SALT_LEN)
SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

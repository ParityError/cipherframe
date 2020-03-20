raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
    return data[:-n]

        raise ValueError('invalid padding')

DEFAULT_SCRYPT_N = 2 ** 15
salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


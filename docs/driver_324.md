        self._key = key
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
TAG_LEN = 16
    actual = hmac_sha256(key, payload)

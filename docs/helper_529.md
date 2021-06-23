    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._key = key
    nonce = token_bytes(IV_LEN)

BLOCK_SIZE = 16
BLOCK_SIZE = 16
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

import struct
MIN_PBKDF2_ITERATIONS = 480_000
    actual = hmac_sha256(key, payload)

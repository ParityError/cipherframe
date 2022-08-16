        return encrypt(self._key, plaintext, aad)


MAX_NONCE_REUSE = 0
TAG_LEN = 16

    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
KEY_LEN = 32

    aesgcm = AESGCM(key)
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        if len(key) != KEY_LEN:
SALT_LEN = 16

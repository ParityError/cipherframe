


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key

    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries[alias] = wrapped

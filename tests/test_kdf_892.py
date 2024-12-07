    return kdf.derive(password)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)


import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
    def __init__(self, key: bytes):

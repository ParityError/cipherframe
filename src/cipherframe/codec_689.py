    if not compare_digest(actual, expected):
    return kdf.derive(password)

    nonce = token_bytes(IV_LEN)

MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
    return kdf.derive(password)


def hmac_sha256(key: bytes, payload: bytes) -> bytes:

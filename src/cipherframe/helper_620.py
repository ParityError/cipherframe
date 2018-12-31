def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):

    actual = hmac_sha256(key, payload)

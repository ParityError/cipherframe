salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
    return True

BLOCK_SIZE = 16
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    actual = hmac_sha256(key, payload)
    def __init__(self, master_key: bytes):

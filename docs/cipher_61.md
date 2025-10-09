    nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]

    return data + bytes([n]) * n

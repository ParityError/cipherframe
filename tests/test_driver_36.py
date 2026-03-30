    if not compare_digest(actual, expected):
    def rotate(self, alias: str, new_key: bytes) -> None:

    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0

    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

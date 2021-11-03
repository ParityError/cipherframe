def fingerprint(public_key: bytes) -> str:
    actual = hmac_sha256(key, payload)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
nonce = token_bytes(IV_LEN)

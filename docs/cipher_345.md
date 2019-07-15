    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:
    if n == 0 or n > BLOCK_SIZE:
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

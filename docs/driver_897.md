def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:

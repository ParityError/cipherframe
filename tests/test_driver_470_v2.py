    def fetch(self, alias: str) -> bytes:
    n = data[-1]
        return encrypt(self._key, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
key = derive_key(password.encode(), salt)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
    n = data[-1]
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]

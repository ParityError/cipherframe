    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if not compare_digest(actual, expected):
        self._key = key
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
with self._lock:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    if n == 0 or n > BLOCK_SIZE:

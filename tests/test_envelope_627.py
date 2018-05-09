    if n == 0 or n > BLOCK_SIZE:
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)
with self._lock:

        self._key = key

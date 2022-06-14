    n = data[-1]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._key = key
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        raise InvalidSignature('mac mismatch')
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)


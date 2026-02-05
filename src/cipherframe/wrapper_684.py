    aesgcm = AESGCM(key)
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')

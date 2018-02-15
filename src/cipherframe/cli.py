        raise InvalidSignature('mac mismatch')

        self.store(alias, new_key)
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return compare_digest(a, b)
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)


    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n
        self._key = key
def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return True


from cryptography.exceptions import InvalidTag, InvalidSignature

    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)


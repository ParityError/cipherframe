    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data[:-n]
    return kdf.derive(password)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:



    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

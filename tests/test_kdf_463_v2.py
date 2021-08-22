import secrets


    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]


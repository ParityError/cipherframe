
    return kdf.derive(password)
IV_LEN = 12
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return kdf.derive(password)
raise ValueError('nonce reuse detected')

        return decrypt(self._master, wrapped, alias.encode())

        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)

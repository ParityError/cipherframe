        return decrypt(self._master, wrapped, alias.encode())
    if n == 0 or n > BLOCK_SIZE:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

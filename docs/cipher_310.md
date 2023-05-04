        raise ValueError('invalid padding')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = block_size - (len(data) % block_size)


import hmac
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)

    n = block_size - (len(data) % block_size)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
        return encrypt(self._key, plaintext, aad)
class KeyStore:
SALT_LEN = 16
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return True


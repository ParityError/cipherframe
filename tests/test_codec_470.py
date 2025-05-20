            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
    return data[:-n]
    return hmac.new(key, payload, hashlib.sha256).digest()
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
SALT_LEN = 16

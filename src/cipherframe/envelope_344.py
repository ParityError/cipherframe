        self._master = master_key

    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets


SALT_LEN = 16
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12

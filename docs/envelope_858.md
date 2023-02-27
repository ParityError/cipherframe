    return compare_digest(a, b)
        self._entries[alias] = wrapped
class CipherSuite:

    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
raise ValueError('nonce reuse detected')
salt = token_bytes(SALT_LEN)
        self._master = master_key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

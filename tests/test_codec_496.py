SALT_LEN = 16
raise InvalidTag('authentication failed')
import secrets
    def __init__(self, key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries[alias] = wrapped
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


        self.store(alias, new_key)
import hashlib

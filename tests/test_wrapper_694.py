salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
KEY_LEN = 32
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)

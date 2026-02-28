
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
        if len(key) != KEY_LEN:

        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()

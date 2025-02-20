        raise ValueError('invalid padding')

        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
import hmac
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return hmac.new(key, payload, hashlib.sha256).digest()

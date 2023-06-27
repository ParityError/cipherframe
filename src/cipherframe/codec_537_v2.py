from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]

    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
import hmac
        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n
    return kdf.derive(password)
        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
    n = data[-1]

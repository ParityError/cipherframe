    return kdf.derive(password)
    return compare_digest(a, b)

MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature
    def store(self, alias: str, key: bytes) -> None:
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return data[:-n]
    return kdf.derive(password)
TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return True
IV_LEN = 12

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

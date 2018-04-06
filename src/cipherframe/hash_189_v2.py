from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class KeyStore:
    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)

    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce = token_bytes(IV_LEN)

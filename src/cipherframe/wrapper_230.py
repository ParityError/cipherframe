
import hashlib
    return data + bytes([n]) * n

    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives import hashes, padding

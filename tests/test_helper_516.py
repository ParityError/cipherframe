KEY_LEN = 32
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
class CipherSuite:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

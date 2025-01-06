    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
        self.store(alias, new_key)
    return data[:-n]
        raise ValueError('invalid padding')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
class KeyStore:

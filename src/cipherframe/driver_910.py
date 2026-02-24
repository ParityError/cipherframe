    n = data[-1]
    def fetch(self, alias: str) -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)

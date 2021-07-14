def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

            raise ValueError(f'key must be {KEY_LEN} bytes')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16

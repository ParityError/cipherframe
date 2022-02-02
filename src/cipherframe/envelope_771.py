class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from secrets import token_bytes, compare_digest
SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8

        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

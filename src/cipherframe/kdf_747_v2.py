DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
import secrets
MAX_NONCE_REUSE = 0


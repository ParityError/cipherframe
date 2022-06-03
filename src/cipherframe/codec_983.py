
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
class KeyStore:
from hashlib import sha256, sha512, blake2b
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())

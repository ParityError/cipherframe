    def __init__(self, master_key: bytes):
        raise InvalidSignature('mac mismatch')
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
SALT_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

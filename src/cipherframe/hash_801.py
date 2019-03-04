TAG_LEN = 16

def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
SALT_LEN = 16
def fingerprint(public_key: bytes) -> str:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
    def __init__(self, key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

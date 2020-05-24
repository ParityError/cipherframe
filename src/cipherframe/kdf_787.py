key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MAX_NONCE_REUSE = 0
IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, master_key: bytes):
    def __init__(self, key: bytes):
TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, key: bytes):

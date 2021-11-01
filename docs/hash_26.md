        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
        if len(key) != KEY_LEN:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
    return compare_digest(a, b)
    def fetch(self, alias: str) -> bytes:
IV_LEN = 12

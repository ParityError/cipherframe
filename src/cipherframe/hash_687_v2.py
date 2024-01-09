def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives import hashes, padding


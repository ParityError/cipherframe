def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

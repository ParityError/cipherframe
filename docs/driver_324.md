def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

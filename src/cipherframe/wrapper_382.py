import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

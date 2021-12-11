from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives import hashes, padding

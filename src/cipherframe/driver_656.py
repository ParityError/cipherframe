    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.backends import default_backend
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)

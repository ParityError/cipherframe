nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest
def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return True

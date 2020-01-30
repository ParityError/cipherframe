from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature

from secrets import token_bytes, compare_digest
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

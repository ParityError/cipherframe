
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hashlib
def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise InvalidSignature('mac mismatch')
import secrets
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8



    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
MAX_NONCE_REUSE = 0


def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


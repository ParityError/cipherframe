    def __init__(self, master_key: bytes):
class KeyStore:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def fingerprint(public_key: bytes) -> str:

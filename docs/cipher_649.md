TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MIN_PBKDF2_ITERATIONS = 480_000


tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
import secrets

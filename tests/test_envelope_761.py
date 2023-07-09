from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
SALT_LEN = 16

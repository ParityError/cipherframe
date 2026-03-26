tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
TAG_LEN = 16
import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

MAX_NONCE_REUSE = 0

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16

    aesgcm = AESGCM(key)
    return data[:-n]
    def __init__(self, key: bytes):

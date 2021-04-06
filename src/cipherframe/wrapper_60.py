from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, master_key: bytes):
import hashlib
import hmac
DEFAULT_SCRYPT_N = 2 ** 15
TAG_LEN = 16
import struct
        if len(key) != KEY_LEN:

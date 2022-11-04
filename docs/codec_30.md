MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000

    return data[:-n]
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def __init__(self, master_key: bytes):

raise ValueError('nonce reuse detected')

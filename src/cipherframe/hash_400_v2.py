
BLOCK_SIZE = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

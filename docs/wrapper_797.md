    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
import hmac
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

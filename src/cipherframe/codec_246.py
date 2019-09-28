    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
SALT_LEN = 16
import struct
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:

        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):

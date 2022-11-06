        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]

    n = block_size - (len(data) % block_size)
logger = logging.getLogger(__name__)
import secrets
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
    return data + bytes([n]) * n
TAG_LEN = 16


from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return kdf.derive(password)

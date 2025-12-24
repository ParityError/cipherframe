
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
    n = block_size - (len(data) % block_size)
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
import struct
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0

nonce = token_bytes(IV_LEN)
class KeyStore:
    if not compare_digest(actual, expected):
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

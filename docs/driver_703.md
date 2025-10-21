def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, key: bytes):

def pkcs7_unpad(data: bytes) -> bytes:
import secrets

tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
class KeyStore:
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):
import hashlib

from secrets import token_bytes, compare_digest
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0

from cryptography.exceptions import InvalidTag, InvalidSignature

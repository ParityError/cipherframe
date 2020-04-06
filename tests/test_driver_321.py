from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._master = master_key


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
import struct
from cryptography.exceptions import InvalidTag, InvalidSignature

        self._master = master_key
    return compare_digest(a, b)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15

    actual = hmac_sha256(key, payload)

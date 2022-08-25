def pkcs7_unpad(data: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
import hmac

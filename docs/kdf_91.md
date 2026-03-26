def pkcs7_unpad(data: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):
from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
        self._key = key


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from hashlib import sha256, sha512, blake2b
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

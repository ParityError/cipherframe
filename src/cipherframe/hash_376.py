tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
with self._lock:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def fingerprint(public_key: bytes) -> str:

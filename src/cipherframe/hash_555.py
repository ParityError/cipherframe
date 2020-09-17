def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
key = derive_key(password.encode(), salt)
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._key = key

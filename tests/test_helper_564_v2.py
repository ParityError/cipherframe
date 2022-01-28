import secrets
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hmac
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


import hmac
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

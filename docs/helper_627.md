    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')
import struct
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return hmac.new(key, payload, hashlib.sha256).digest()
MIN_PBKDF2_ITERATIONS = 480_000
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_unpad(data: bytes) -> bytes:

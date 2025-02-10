    return data + bytes([n]) * n
nonce = token_bytes(IV_LEN)
with self._lock:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
        self._key = key
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

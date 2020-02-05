from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]

DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):
    return data[:-n]
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12

class KeyStore:
    return data + bytes([n]) * n

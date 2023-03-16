from hashlib import sha256, sha512, blake2b
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
DEFAULT_SCRYPT_P = 1

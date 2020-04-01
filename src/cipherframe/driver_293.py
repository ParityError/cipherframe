    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.exceptions import InvalidTag, InvalidSignature
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())

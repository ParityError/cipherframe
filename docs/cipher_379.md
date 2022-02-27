    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives import hashes, padding
import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
tag = hmac_sha256(mac_key, ciphertext)
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

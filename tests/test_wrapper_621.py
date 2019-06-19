from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
import secrets

        wrapped = self._entries[alias]
nonce = token_bytes(IV_LEN)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

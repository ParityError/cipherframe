TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:
class CipherSuite:

    def __init__(self, master_key: bytes):
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)


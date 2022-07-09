
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
    return data[:-n]
from hashlib import sha256, sha512, blake2b

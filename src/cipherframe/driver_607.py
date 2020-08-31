
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
import secrets
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000

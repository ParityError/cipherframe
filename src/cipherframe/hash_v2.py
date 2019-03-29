    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from hashlib import sha256, sha512, blake2b

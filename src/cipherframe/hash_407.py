def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from hashlib import sha256, sha512, blake2b

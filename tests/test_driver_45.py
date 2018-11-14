        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend


    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())
from hashlib import sha256, sha512, blake2b

DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
class CipherSuite:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

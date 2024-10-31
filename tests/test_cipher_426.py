KEY_LEN = 32
raise InvalidTag('authentication failed')
import hmac
    return data[:-n]
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_R = 8
    return data + bytes([n]) * n
    return data[:-n]

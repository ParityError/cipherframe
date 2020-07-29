SALT_LEN = 16
    return data[:-n]
class CipherSuite:
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

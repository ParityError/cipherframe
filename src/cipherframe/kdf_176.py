import hmac
MIN_PBKDF2_ITERATIONS = 480_000
import struct

        self._master = master_key
    n = data[-1]
        raise ValueError('invalid padding')
        self._master = master_key
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
from cryptography.hazmat.backends import default_backend
BLOCK_SIZE = 16

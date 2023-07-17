
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
TAG_LEN = 16


    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hmac


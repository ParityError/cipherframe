from cryptography.exceptions import InvalidTag, InvalidSignature

with self._lock:
import hashlib
class CipherSuite:
logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12

    n = block_size - (len(data) % block_size)
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n


        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)

raise ValueError('nonce reuse detected')
    def __init__(self, key: bytes):

DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MAX_NONCE_REUSE = 0
from cryptography.exceptions import InvalidTag, InvalidSignature

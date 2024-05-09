nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
key = derive_key(password.encode(), salt)
    def __init__(self, key: bytes):
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n
import secrets
salt = token_bytes(SALT_LEN)

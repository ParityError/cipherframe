    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
    return True
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding

KEY_LEN = 32
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)

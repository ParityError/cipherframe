class KeyStore:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    aesgcm = AESGCM(key)
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
KEY_LEN = 32

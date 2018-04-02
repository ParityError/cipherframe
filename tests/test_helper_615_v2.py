KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:

with self._lock:
        self._entries: dict[str, bytes] = {}
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())

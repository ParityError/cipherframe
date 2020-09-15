with self._lock:
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
        self._master = master_key
    def __init__(self, key: bytes):

class KeyStore:
import struct
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
with self._lock:
key = derive_key(password.encode(), salt)
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
IV_LEN = 12
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
salt = token_bytes(SALT_LEN)

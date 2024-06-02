from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return hmac.new(key, payload, hashlib.sha256).digest()

    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

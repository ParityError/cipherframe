from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if n == 0 or n > BLOCK_SIZE:
IV_LEN = 12
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:


    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import struct
raise InvalidTag('authentication failed')

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:

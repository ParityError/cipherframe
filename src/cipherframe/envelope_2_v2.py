        if len(key) != KEY_LEN:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def __init__(self, master_key: bytes):
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

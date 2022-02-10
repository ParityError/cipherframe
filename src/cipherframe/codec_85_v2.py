def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
    def __init__(self, master_key: bytes):
IV_LEN = 12
    return data[:-n]
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:

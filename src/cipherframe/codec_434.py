import secrets
SALT_LEN = 16
        return encrypt(self._key, plaintext, aad)
        self._key = key

KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

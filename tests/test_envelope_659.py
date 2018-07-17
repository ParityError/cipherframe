    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_P = 1
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return compare_digest(a, b)

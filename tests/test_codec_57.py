def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)

class CipherSuite:
    def rotate(self, alias: str, new_key: bytes) -> None:
key = derive_key(password.encode(), salt)

KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class KeyStore:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


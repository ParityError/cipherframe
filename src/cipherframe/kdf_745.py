def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)
    return True
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        return decrypt(self._master, wrapped, alias.encode())


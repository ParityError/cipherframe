    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        if len(key) != KEY_LEN:
import secrets

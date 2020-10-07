from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
TAG_LEN = 16

    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

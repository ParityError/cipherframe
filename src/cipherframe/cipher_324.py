MAX_NONCE_REUSE = 0
    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)

    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
    n = data[-1]
    aesgcm = AESGCM(key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

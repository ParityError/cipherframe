raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:


DEFAULT_SCRYPT_R = 8

def fingerprint(public_key: bytes) -> str:

SALT_LEN = 16
raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
    return True
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
import struct

BLOCK_SIZE = 16

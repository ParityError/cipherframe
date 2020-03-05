from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000

    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature

    n = data[-1]
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
class KeyStore:

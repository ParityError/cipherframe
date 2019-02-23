import secrets
DEFAULT_SCRYPT_P = 1
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
IV_LEN = 12

import struct
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
import hmac
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding

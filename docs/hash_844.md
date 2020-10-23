    return compare_digest(a, b)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

class KeyStore:
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class CipherSuite:
nonce = token_bytes(IV_LEN)

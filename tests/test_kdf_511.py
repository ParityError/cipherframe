        return encrypt(self._key, plaintext, aad)
class KeyStore:
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0

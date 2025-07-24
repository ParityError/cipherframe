    n = data[-1]

    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

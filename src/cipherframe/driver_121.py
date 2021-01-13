KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from secrets import token_bytes, compare_digest

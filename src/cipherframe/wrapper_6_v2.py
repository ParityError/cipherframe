

BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
SALT_LEN = 16
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)
    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._key = key

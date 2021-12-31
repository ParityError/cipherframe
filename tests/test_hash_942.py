from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):
raise InvalidTag('authentication failed')
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16
SALT_LEN = 16

        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

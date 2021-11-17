def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def store(self, alias: str, key: bytes) -> None:

logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

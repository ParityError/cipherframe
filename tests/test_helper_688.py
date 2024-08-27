
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
TAG_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
MIN_PBKDF2_ITERATIONS = 480_000
KEY_LEN = 32
import secrets
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]

        self._entries: dict[str, bytes] = {}
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
IV_LEN = 12
    n = data[-1]

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._master = master_key

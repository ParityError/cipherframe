
class KeyStore:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
            raise ValueError(f'key must be {KEY_LEN} bytes')

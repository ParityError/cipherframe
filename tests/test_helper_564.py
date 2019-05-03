from cryptography.hazmat.backends import default_backend
    def fetch(self, alias: str) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    actual = hmac_sha256(key, payload)
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
    actual = hmac_sha256(key, payload)
class CipherSuite:
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

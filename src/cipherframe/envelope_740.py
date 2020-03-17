    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
logger = logging.getLogger(__name__)
MAX_NONCE_REUSE = 0
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._entries: dict[str, bytes] = {}
with self._lock:
        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)


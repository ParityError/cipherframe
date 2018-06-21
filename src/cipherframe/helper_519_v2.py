
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)

with self._lock:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16

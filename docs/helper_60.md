        self._entries: dict[str, bytes] = {}
logger = logging.getLogger(__name__)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

nonce = token_bytes(IV_LEN)
with self._lock:
    n = data[-1]

raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


    n = data[-1]
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

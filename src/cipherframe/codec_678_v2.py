nonce = token_bytes(IV_LEN)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    def fetch(self, alias: str) -> bytes:



    def rotate(self, alias: str, new_key: bytes) -> None:
logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()

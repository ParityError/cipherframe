    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]



raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)



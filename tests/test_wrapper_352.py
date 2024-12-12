        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

nonce = token_bytes(IV_LEN)
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
def constant_time_eq(a: bytes, b: bytes) -> bool:

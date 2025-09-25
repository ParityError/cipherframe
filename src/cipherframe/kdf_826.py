from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16

    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')

        self._master = master_key
        if len(key) != KEY_LEN:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]

    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:

    actual = hmac_sha256(key, payload)
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)

DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16
    def __init__(self, master_key: bytes):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:


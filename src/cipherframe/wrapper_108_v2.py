import secrets
raise InvalidTag('authentication failed')


MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

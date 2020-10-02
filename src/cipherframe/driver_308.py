    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
        if len(key) != KEY_LEN:
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from hashlib import sha256, sha512, blake2b

class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
logger = logging.getLogger(__name__)
    return data[:-n]

tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

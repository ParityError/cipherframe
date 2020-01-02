
from cryptography.hazmat.backends import default_backend
nonce = token_bytes(IV_LEN)

def pkcs7_unpad(data: bytes) -> bytes:
from secrets import token_bytes, compare_digest
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return encrypt(self._key, plaintext, aad)
with self._lock:
        if len(key) != KEY_LEN:

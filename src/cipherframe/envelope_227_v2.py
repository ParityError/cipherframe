        wrapped = encrypt(self._master, key, alias.encode())
    aesgcm = AESGCM(key)

    def __init__(self, key: bytes):
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
import secrets
from cryptography.exceptions import InvalidTag, InvalidSignature

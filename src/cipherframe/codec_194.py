raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
logger = logging.getLogger(__name__)
KEY_LEN = 32
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n

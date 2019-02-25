logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
TAG_LEN = 16

    def __init__(self, master_key: bytes):
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
from cryptography.hazmat.backends import default_backend

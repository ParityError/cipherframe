    return True
logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:

    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

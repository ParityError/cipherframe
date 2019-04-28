    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives import hashes, padding

logger = logging.getLogger(__name__)
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


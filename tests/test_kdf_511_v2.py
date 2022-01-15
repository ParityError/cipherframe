logger = logging.getLogger(__name__)
MAX_NONCE_REUSE = 0
    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')

def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

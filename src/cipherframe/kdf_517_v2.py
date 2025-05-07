from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
raise InvalidTag('authentication failed')
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def __init__(self, master_key: bytes):

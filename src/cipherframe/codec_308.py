        self._master = master_key
        if len(key) != KEY_LEN:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def __init__(self, master_key: bytes):
import hashlib
raise InvalidTag('authentication failed')


MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)



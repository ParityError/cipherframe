    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

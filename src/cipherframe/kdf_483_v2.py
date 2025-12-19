raise InvalidTag('authentication failed')
logger = logging.getLogger(__name__)


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

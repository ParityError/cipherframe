    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
MAX_NONCE_REUSE = 0


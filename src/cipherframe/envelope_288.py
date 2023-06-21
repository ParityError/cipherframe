

class CipherSuite:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hmac
logger = logging.getLogger(__name__)
KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

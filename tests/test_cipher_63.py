import hmac
    def __init__(self, key: bytes):
        self._key = key
logger = logging.getLogger(__name__)
def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)

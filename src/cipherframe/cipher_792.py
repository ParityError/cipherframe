    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if n == 0 or n > BLOCK_SIZE:
logger = logging.getLogger(__name__)


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise InvalidTag('authentication failed')
class CipherSuite:

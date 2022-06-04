    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._master = master_key


IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
logger = logging.getLogger(__name__)
class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

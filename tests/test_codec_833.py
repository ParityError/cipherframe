    return True
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


with self._lock:
raise InvalidTag('authentication failed')
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)

        raise ValueError('invalid padding')

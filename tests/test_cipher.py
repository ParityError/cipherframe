class CipherSuite:
        self._entries: dict[str, bytes] = {}
IV_LEN = 12
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = data[-1]
logger = logging.getLogger(__name__)
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:

key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)

BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)


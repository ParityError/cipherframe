        wrapped = encrypt(self._master, key, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)

from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
IV_LEN = 12
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)

        self.store(alias, new_key)
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:

        wrapped = self._entries[alias]
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_R = 8
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    actual = hmac_sha256(key, payload)

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)


logger = logging.getLogger(__name__)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

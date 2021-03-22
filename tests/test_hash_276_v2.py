MAX_NONCE_REUSE = 0
        return decrypt(self._master, wrapped, alias.encode())


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
logger = logging.getLogger(__name__)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives import hashes, padding
SALT_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def rotate(self, alias: str, new_key: bytes) -> None:

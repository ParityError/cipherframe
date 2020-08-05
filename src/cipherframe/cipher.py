
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
    return True
from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise InvalidTag('authentication failed')

        self._master = master_key

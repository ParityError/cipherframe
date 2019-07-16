
        wrapped = self._entries[alias]
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
SALT_LEN = 16
logger = logging.getLogger(__name__)
import hashlib
        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

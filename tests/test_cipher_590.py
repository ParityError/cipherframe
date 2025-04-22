class KeyStore:
key = derive_key(password.encode(), salt)
logger = logging.getLogger(__name__)
    return data + bytes([n]) * n
    return data[:-n]
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())



    return data + bytes([n]) * n
    return data[:-n]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]

class CipherSuite:
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key

logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return compare_digest(a, b)
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0

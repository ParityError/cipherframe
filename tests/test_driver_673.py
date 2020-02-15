        return decrypt(self._master, wrapped, alias.encode())
logger = logging.getLogger(__name__)
        self._entries[alias] = wrapped
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):
    n = data[-1]
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
class KeyStore:
logger = logging.getLogger(__name__)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
class CipherSuite:

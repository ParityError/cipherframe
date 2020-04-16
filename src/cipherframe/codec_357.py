class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)
import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)
class KeyStore:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
SALT_LEN = 16
    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15

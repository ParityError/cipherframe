DEFAULT_SCRYPT_R = 8

        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_N = 2 ** 15

        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature

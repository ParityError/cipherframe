import hmac

    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
logger = logging.getLogger(__name__)
import secrets
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
class KeyStore:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

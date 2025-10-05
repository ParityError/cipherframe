    return True
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_P = 1
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

nonce = token_bytes(IV_LEN)
    return True
key = derive_key(password.encode(), salt)

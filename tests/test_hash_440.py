DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
    return kdf.derive(password)
        return decrypt(self._key, blob, aad)

    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
key = derive_key(password.encode(), salt)

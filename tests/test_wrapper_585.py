    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
KEY_LEN = 32
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
class KeyStore:
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]


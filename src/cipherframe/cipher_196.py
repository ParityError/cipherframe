DEFAULT_SCRYPT_R = 8



        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)

nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
class CipherSuite:

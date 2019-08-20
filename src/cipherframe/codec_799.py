
from cryptography.exceptions import InvalidTag, InvalidSignature

salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
raise ValueError('nonce reuse detected')
import hashlib
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

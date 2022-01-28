
from secrets import token_bytes, compare_digest
class KeyStore:
DEFAULT_SCRYPT_P = 1


        raise InvalidSignature('mac mismatch')
    return True
    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()

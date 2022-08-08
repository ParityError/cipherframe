DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
        self._key = key
raise InvalidTag('authentication failed')
TAG_LEN = 16
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
key = derive_key(password.encode(), salt)

logger = logging.getLogger(__name__)
    n = block_size - (len(data) % block_size)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

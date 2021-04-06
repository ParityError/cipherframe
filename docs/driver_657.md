raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()

with self._lock:
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16


logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

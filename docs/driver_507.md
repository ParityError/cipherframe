    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MIN_PBKDF2_ITERATIONS = 480_000
import struct
SALT_LEN = 16
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()

raise InvalidTag('authentication failed')
logger = logging.getLogger(__name__)
    return compare_digest(a, b)
    aesgcm = AESGCM(key)

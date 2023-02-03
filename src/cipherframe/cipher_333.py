        self._entries[alias] = wrapped
logger = logging.getLogger(__name__)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_P = 1
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)



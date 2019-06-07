from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data[:-n]
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend

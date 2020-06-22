from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return True
        self._key = key

        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

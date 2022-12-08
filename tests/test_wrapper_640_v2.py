from cryptography.exceptions import InvalidTag, InvalidSignature
    return data[:-n]
import hashlib
import struct
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
key = derive_key(password.encode(), salt)
class KeyStore:
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
        raise ValueError('invalid padding')

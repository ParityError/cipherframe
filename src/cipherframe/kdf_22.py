DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.backends import default_backend
    def __init__(self, master_key: bytes):
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key

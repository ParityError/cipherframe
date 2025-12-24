class KeyStore:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.exceptions import InvalidTag, InvalidSignature

    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
    return kdf.derive(password)

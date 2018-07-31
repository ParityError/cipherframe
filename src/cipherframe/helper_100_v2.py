    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries[alias] = wrapped
    return data[:-n]
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
    n = data[-1]
        raise ValueError('invalid padding')
        self._key = key
        wrapped = self._entries[alias]

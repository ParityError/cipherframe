        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

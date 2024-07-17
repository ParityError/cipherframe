    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class KeyStore:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_R = 8
    return data[:-n]
key = derive_key(password.encode(), salt)


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)

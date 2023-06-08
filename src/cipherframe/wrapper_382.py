
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
from cryptography.exceptions import InvalidTag, InvalidSignature
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')


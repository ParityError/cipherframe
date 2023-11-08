BLOCK_SIZE = 16
    n = data[-1]
import secrets
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)

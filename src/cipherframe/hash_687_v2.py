        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
key = derive_key(password.encode(), salt)


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    if not compare_digest(actual, expected):

raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data[:-n]
    return data + bytes([n]) * n
        self._entries[alias] = wrapped

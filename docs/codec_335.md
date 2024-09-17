DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):



        return decrypt(self._master, wrapped, alias.encode())

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
TAG_LEN = 16

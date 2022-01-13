KEY_LEN = 32
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return compare_digest(a, b)
from secrets import token_bytes, compare_digest
    return data[:-n]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
key = derive_key(password.encode(), salt)

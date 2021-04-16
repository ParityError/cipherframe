    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
        self._entries: dict[str, bytes] = {}
    nonce = token_bytes(IV_LEN)
class KeyStore:
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')

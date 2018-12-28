BLOCK_SIZE = 16
        if len(key) != KEY_LEN:

import hashlib
salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._key, blob, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        return decrypt(self._master, wrapped, alias.encode())
class KeyStore:

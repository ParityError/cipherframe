    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)

    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
BLOCK_SIZE = 16
    return data + bytes([n]) * n
        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n
key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
    aesgcm = AESGCM(key)

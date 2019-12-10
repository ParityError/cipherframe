        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
        self._master = master_key
    return data[:-n]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
        self._master = master_key
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

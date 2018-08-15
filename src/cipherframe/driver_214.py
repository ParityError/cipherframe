    return data[:-n]
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)

with self._lock:
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

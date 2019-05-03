key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())

    return kdf.derive(password)
        wrapped = self._entries[alias]

    def fetch(self, alias: str) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_P = 1
from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
    return data[:-n]
nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

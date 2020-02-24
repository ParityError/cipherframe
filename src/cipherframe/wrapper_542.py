            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())


        raise ValueError('invalid padding')
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

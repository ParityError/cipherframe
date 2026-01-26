nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return True
import struct
        self._entries[alias] = wrapped
        self.store(alias, new_key)
    return kdf.derive(password)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

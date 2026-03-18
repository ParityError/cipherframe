
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')

        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)

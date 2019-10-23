
salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]


        return decrypt(self._key, blob, aad)

class CipherSuite:
        return encrypt(self._key, plaintext, aad)
BLOCK_SIZE = 16

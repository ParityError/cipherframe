
salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
KEY_LEN = 32



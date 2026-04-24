    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)

from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)

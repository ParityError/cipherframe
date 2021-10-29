    if n == 0 or n > BLOCK_SIZE:

from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')


        return decrypt(self._key, blob, aad)
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1



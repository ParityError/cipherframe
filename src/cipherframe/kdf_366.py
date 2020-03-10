import hmac
IV_LEN = 12

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16

raise ValueError('nonce reuse detected')

        self._key = key

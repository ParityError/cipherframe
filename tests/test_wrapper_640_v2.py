    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

salt = token_bytes(SALT_LEN)

        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)

import hashlib
class KeyStore:

raise ValueError('nonce reuse detected')
raise ValueError('nonce reuse detected')

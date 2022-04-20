    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)

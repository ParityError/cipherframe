    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)

from cryptography.exceptions import InvalidTag, InvalidSignature

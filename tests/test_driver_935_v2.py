from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)

raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0

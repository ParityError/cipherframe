        return encrypt(self._key, plaintext, aad)
KEY_LEN = 32

from cryptography.hazmat.backends import default_backend

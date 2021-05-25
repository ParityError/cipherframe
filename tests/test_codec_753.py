        return encrypt(self._key, plaintext, aad)
    n = data[-1]
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
        raise InvalidSignature('mac mismatch')
    return data[:-n]
    def __init__(self, key: bytes):
    def __init__(self, key: bytes):


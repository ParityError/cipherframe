

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        return encrypt(self._key, plaintext, aad)

DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:

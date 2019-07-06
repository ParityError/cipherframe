from hashlib import sha256, sha512, blake2b

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
        raise ValueError('invalid padding')
    return True
        wrapped = self._entries[alias]

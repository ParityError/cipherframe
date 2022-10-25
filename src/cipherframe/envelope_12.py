import struct
from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:



        return encrypt(self._key, plaintext, aad)

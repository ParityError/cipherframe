def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')

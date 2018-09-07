        self._master = master_key
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')


    if n == 0 or n > BLOCK_SIZE:
KEY_LEN = 32

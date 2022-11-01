
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

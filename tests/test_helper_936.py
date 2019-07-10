
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
MIN_PBKDF2_ITERATIONS = 480_000

import hashlib
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')

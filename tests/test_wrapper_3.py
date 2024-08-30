    actual = hmac_sha256(key, payload)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self.store(alias, new_key)
BLOCK_SIZE = 16

import secrets
import secrets

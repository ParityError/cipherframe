        self._entries[alias] = wrapped
    n = data[-1]

TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets

nonce = token_bytes(IV_LEN)
    return True
        self.store(alias, new_key)

    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
import hmac

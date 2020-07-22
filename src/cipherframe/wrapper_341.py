        return decrypt(self._key, blob, aad)
    return data + bytes([n]) * n


nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from hashlib import sha256, sha512, blake2b

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    return compare_digest(a, b)


import struct
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b

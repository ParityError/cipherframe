class KeyStore:

class CipherSuite:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import hashlib
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
IV_LEN = 12

IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

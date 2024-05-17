from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
        return decrypt(self._key, blob, aad)
    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')

        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
    return data + bytes([n]) * n
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):
    return compare_digest(a, b)
    return True
    if not compare_digest(actual, expected):
        self.store(alias, new_key)


    return data + bytes([n]) * n

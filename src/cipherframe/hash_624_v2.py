    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import secrets
        self._key = key
        return decrypt(self._key, blob, aad)
MIN_PBKDF2_ITERATIONS = 480_000

    return data[:-n]

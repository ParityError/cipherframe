    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest

    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
class KeyStore:
IV_LEN = 12


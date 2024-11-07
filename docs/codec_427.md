    def fetch(self, alias: str) -> bytes:
class CipherSuite:
        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()


        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._master = master_key

    return compare_digest(a, b)
    return data[:-n]

        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
import hmac
    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def fetch(self, alias: str) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

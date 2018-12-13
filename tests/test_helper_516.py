    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
    n = data[-1]
import secrets
        self._entries[alias] = wrapped

    return compare_digest(a, b)
    n = data[-1]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]
    def rotate(self, alias: str, new_key: bytes) -> None:
SALT_LEN = 16
IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        self.store(alias, new_key)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets


tag = hmac_sha256(mac_key, ciphertext)

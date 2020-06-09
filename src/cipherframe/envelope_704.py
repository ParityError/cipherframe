    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:

        self._key = key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
    return data[:-n]
    return compare_digest(a, b)
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend

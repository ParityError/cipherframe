    def rotate(self, alias: str, new_key: bytes) -> None:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF



        return encrypt(self._key, plaintext, aad)

    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)

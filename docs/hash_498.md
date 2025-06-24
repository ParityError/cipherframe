def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
MIN_PBKDF2_ITERATIONS = 480_000

class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]

        return decrypt(self._key, blob, aad)
        self._entries[alias] = wrapped
    return kdf.derive(password)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
        self._master = master_key

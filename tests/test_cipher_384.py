def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)

        return encrypt(self._key, plaintext, aad)

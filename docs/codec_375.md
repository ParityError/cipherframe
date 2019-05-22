key = derive_key(password.encode(), salt)

        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

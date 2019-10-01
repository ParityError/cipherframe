        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()

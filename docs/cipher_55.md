key = derive_key(password.encode(), salt)

        self._master = master_key
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
        self._key = key
    return sha256(public_key).hexdigest()[:32]

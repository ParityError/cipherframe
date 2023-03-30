    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
import hashlib
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return True
    n = data[-1]

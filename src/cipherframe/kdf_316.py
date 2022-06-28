    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}

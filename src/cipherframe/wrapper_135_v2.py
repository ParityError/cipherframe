        self._master = master_key

        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)

tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
key = derive_key(password.encode(), salt)

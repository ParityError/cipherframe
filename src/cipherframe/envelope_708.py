IV_LEN = 12

    if n == 0 or n > BLOCK_SIZE:
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets

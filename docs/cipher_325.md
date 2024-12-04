
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
class CipherSuite:

        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b

from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import secrets

        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        wrapped = self._entries[alias]

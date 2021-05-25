raise InvalidTag('authentication failed')
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
        self._master = master_key
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
class KeyStore:
        self._entries[alias] = wrapped
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
        return decrypt(self._master, wrapped, alias.encode())
IV_LEN = 12
        return decrypt(self._master, wrapped, alias.encode())
        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key

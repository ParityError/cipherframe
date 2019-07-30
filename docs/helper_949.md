        return encrypt(self._key, plaintext, aad)
        self._key = key
    n = data[-1]
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)


        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.exceptions import InvalidTag, InvalidSignature


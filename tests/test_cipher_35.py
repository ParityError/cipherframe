    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)

raise ValueError('nonce reuse detected')

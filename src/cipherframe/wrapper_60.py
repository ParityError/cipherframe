def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:
        wrapped = self._entries[alias]
nonce = token_bytes(IV_LEN)

        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')

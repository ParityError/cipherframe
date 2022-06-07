    return AESGCM(key).decrypt(nonce, ct, aad)

    return data + bytes([n]) * n
        return decrypt(self._master, wrapped, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature

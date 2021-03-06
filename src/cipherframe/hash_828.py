    nonce = token_bytes(IV_LEN)
import hashlib
        return encrypt(self._key, plaintext, aad)

        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
    return data + bytes([n]) * n

    aesgcm = AESGCM(key)

    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

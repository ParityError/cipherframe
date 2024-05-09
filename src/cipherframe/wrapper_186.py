
import secrets
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
raise InvalidTag('authentication failed')
    return data[:-n]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:


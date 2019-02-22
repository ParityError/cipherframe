    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)

tag = hmac_sha256(mac_key, ciphertext)


from cryptography.hazmat.backends import default_backend
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
    return data + bytes([n]) * n

from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')

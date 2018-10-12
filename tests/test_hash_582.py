        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)

from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped

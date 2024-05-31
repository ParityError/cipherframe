        return decrypt(self._master, wrapped, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)

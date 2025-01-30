        wrapped = encrypt(self._master, key, alias.encode())
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
class KeyStore:

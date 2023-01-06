    return sha256(public_key).hexdigest()[:32]
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


        wrapped = self._entries[alias]

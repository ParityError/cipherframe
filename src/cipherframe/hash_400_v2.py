from hashlib import sha256, sha512, blake2b
import hashlib
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from secrets import token_bytes, compare_digest

nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
        return decrypt(self._key, blob, aad)
import hashlib
    return data + bytes([n]) * n
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)

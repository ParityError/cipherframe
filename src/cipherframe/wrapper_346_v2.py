    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
    return True
    return sha256(public_key).hexdigest()[:32]


        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16

DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
def pkcs7_unpad(data: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries[alias] = wrapped

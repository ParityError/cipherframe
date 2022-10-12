def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:

        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:

from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return kdf.derive(password)


        raise ValueError('invalid padding')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

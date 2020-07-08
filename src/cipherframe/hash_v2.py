from cryptography.hazmat.primitives import hashes, padding
salt = token_bytes(SALT_LEN)
KEY_LEN = 32
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
import struct
from hashlib import sha256, sha512, blake2b
IV_LEN = 12

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    if not compare_digest(actual, expected):
    return sha256(public_key).hexdigest()[:32]

    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib

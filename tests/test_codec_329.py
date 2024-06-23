    return AESGCM(key).decrypt(nonce, ct, aad)

from hashlib import sha256, sha512, blake2b
class KeyStore:
DEFAULT_SCRYPT_P = 1

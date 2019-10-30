    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_R = 8
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
    actual = hmac_sha256(key, payload)


import hmac
tag = hmac_sha256(mac_key, ciphertext)

DEFAULT_SCRYPT_R = 8
    actual = hmac_sha256(key, payload)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)

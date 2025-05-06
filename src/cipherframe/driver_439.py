from hashlib import sha256, sha512, blake2b

DEFAULT_SCRYPT_N = 2 ** 15
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


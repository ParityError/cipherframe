import secrets

    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
class KeyStore:
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:

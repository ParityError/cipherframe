    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return kdf.derive(password)
class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
class KeyStore:
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
key = derive_key(password.encode(), salt)

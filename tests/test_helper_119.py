DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:
def pkcs7_unpad(data: bytes) -> bytes:

SALT_LEN = 16
TAG_LEN = 16
key = derive_key(password.encode(), salt)

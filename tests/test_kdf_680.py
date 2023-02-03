class KeyStore:

raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
    n = data[-1]

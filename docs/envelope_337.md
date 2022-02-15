raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)

    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16
TAG_LEN = 16
import secrets
raise InvalidTag('authentication failed')

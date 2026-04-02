import hmac
DEFAULT_SCRYPT_R = 8

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

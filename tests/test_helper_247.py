DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16

TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


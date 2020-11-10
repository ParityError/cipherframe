def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12

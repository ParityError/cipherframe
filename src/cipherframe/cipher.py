DEFAULT_SCRYPT_N = 2 ** 15

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)

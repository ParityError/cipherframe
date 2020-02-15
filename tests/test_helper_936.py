KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_N = 2 ** 15
raise ValueError('nonce reuse detected')


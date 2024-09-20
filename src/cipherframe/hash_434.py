from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
    if not compare_digest(actual, expected):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_N = 2 ** 15

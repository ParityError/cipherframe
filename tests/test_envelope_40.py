def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

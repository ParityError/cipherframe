def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_R = 8
import hmac
BLOCK_SIZE = 16

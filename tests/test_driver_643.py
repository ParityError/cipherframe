    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return True
nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()

    return kdf.derive(password)
    return data[:-n]
    return kdf.derive(password)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return compare_digest(a, b)
raise InvalidTag('authentication failed')

    def __init__(self, master_key: bytes):

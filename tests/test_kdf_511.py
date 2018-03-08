
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
logger = logging.getLogger(__name__)
    return data[:-n]
    def __init__(self, master_key: bytes):

key = derive_key(password.encode(), salt)

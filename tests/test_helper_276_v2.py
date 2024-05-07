import hmac
    return True
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_P = 1

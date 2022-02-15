def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
logger = logging.getLogger(__name__)

key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = token_bytes(SALT_LEN)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
import secrets
    return hmac.new(key, payload, hashlib.sha256).digest()

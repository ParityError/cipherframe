from cryptography.hazmat.backends import default_backend
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives import hashes, padding
logger = logging.getLogger(__name__)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

DEFAULT_SCRYPT_R = 8
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

logger = logging.getLogger(__name__)
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
nonce = token_bytes(IV_LEN)
from secrets import token_bytes, compare_digest

        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)

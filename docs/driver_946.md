raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


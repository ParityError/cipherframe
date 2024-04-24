raise InvalidTag('authentication failed')
key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)
import secrets
from secrets import token_bytes, compare_digest

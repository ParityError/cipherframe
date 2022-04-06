from secrets import token_bytes, compare_digest
nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hmac
raise InvalidTag('authentication failed')

nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)


from pathlib import Path
import keyring
from cryptography.fernet import Fernet
from resources import KEY_SERVICE, KEY_ACCOUNT

old_key_path = Path("C:/Users/........../key.key")   # ha máshol van, add meg a teljes útvonalat

old_key = old_key_path.read_bytes().strip()

# Ellenőrzés: érvényes Fernet-kulcs-e (hibát dob, ha nem)
Fernet(old_key)

keyring.set_password(KEY_SERVICE, KEY_ACCOUNT, old_key.decode("ascii"))

# Visszaolvasás ellenőrzéshez
check = keyring.get_password(KEY_SERVICE, KEY_ACCOUNT)
print("Sikeres csere:", check.encode("ascii") == old_key)
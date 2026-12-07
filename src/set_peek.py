# Sets the password for #peek (unlocks every day in one tab, for testing).
# Run from the project root:  python3 src/set_peek.py
# The password itself is never saved: only a scrambled form (PBKDF2-SHA256 with a random salt) goes into build.py.
# Then rebuild: python3 src/build.py
import getpass, hashlib, os, pathlib, re, json
pw = getpass.getpass('New peek password (nothing shows while you type): ')
if pw != getpass.getpass('Same password again: '):
    raise SystemExit('The two passwords are different. Nothing changed.')
if len(pw) < 10:
    raise SystemExit('Use at least 10 characters (a few words together is easy to remember). Nothing changed.')
salt, it = os.urandom(16), 200000
h = hashlib.pbkdf2_hmac('sha256', pw.encode(), salt, it).hex()
p = pathlib.Path(__file__).with_name('build.py')
s = p.read_text(encoding='utf-8')
val = json.dumps({'s': salt.hex(), 'i': it, 'h': h})
s, n = re.subn(r'^PEEK = .*?(?=\s+#)', lambda m: 'PEEK = ' + val, s, count=1, flags=re.M)
if n != 1: raise SystemExit('Could not find the PEEK line in build.py.')
p.write_text(s, encoding='utf-8')
print('Done. Now run: python3 src/build.py')

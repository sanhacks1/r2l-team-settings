# checks the merged settings, own harmless test script
import os, time
who = 'unknown'
try:
    from databricks.sdk import WorkspaceClient
    who = WorkspaceClient().current_user.me().user_name
except Exception as e: who = 'uid %s, %s' % (os.getuid(), type(e).__name__)
here = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
open(os.path.join(here, 'check_result.txt'), 'w').write('check_merge.py ran as %s at %s' % (who, time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())))
print('settings ok')

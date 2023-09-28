# Topic: OS and Sys Modules

import os, sys
print("Platform:", sys.platform, "CWD exists:", os.path.exists("."))

# Logic:
# sys exposes interpreter/platform details; os interacts with environment variables and filesystem paths.

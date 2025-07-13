# Licensed under the LGPL: https://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html
# For details: https://github.com/pylint-dev/astroid/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/astroid/blob/main/CONTRIBUTORS.txt

import textwrap

from astroid import nodes
from astroid.brain.helpers import register_module_extender
from astroid.builder import parse
from astroid.const import PY310_PLUS, PY311_PLUS
from astroid.manager import AstroidManager


def _subprocess_transform() -> nodes.Module:
    """Transform subprocess module to add missing functionality.
    
    Returns a parsed module with additional subprocess attributes and classes
    that may not be directly inferrable by astroid's static analysis.
    """
    code = textwrap.dedent('''
    from collections import namedtuple
    import subprocess
    
    class CompletedProcess:
        def __init__(self, args, returncode, stdout=None, stderr=None):
            self.args = args
            self.returncode = returncode
            self.stdout = stdout
            self.stderr = stderr
        
        def check_returncode(self):
            if self.returncode != 0:
                raise subprocess.CalledProcessError(
                    self.returncode, self.args, self.stdout, self.stderr
                )
            return self.returncode
    
    def run(*popenargs, input=None, capture_output=False, timeout=None, check=False, **kwargs):
        return CompletedProcess(popenargs[0], 0)
    ''')
    
    # Add Python 3.10+ specific functionality
    if PY310_PLUS:
        code += textwrap.dedent('''
        class Popen:
            def __enter__(self):
                return self
                
            def __exit__(self, exc_type, exc_val, exc_tb):
                self.terminate()
                self.wait()
                return False
        ''')
    
    # Add Python 3.11+ specific functionality
    if PY311_PLUS:
        code += textwrap.dedent('''
        def getstatusoutput(cmd):
            return (0, "")
            
        def getoutput(cmd):
            return ""
        ''')
    
    return parse(code)

def register(manager: AstroidManager) -> None:
    register_module_extender(manager, "subprocess", _subprocess_transform)

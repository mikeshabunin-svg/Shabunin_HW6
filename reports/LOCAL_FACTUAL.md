# Static analysis: factual report

UTC: 2026-12-03T20:49:11.245354+00:00
Python: 3.13.5
Platform: Linux-6.18.64-x86_64-with-glibc2.41
Commit: local

## Installed versions

- black: NOT INSTALLED
- flake8: NOT INSTALLED
- flake8-cognitive-complexity: NOT INSTALLED
- cognitive-complexity: NOT INSTALLED
- pyrefly: NOT INSTALLED
- vulture: NOT INSTALLED
- bandit: NOT INSTALLED
- pytest: 9.0.2
- javaobj-py3: NOT INSTALLED
- requests: 2.32.5

## Before: original snapshot (diagnostic)

| Step | Exit code | Status |
|---|---:|---|
| 01 Black | 1 | FAIL (baseline, not a release gate) |
| 02 Flake8 | 1 | FAIL (baseline, not a release gate) |
| 03 Cognitive complexity | 1 | FAIL (baseline, not a release gate) |
| 04 Pyrefly | 127 | FAIL (baseline, not a release gate) |
| 05 Vulture | 127 | FAIL (baseline, not a release gate) |
| 06 Bandit | 127 | FAIL (baseline, not a release gate) |
| 07 Pytest | 2 | FAIL (baseline, not a release gate) |
| 08 Vulture tests (diagnostic) | 127 | FAIL (baseline, not a release gate) |
| 09 Bandit tests (diagnostic) | 127 | FAIL (baseline, not a release gate) |

### 01 Black

Command: `/opt/pyvenv/bin/python -m black --check --diff src`

Exit code: **1**

````text
/opt/pyvenv/bin/python: No module named black
````

### 02 Flake8

Command: `/opt/pyvenv/bin/python -m flake8 src --extend-ignore=CCR001`

Exit code: **1**

````text
/opt/pyvenv/bin/python: No module named flake8
````

### 03 Cognitive complexity

Command: `/opt/pyvenv/bin/python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Exit code: **1**

````text
/opt/pyvenv/bin/python: No module named flake8
````

### 04 Pyrefly

Command: `pyrefly check`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'pyrefly'
````

### 05 Vulture

Command: `vulture src`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'vulture'
````

### 06 Bandit

Command: `bandit -r src`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'bandit'
````

### 07 Pytest

Command: `/opt/pyvenv/bin/python -m pytest -q`

Exit code: **2**

````text

==================================== ERRORS ====================================
________ ERROR collecting tests/ru/hse/client/TestServerClientSystem.py ________
ImportError while importing test module '/tmp/hw6-original-f5qxntsk/tests/ru/hse/client/TestServerClientSystem.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/ru/hse/client/TestServerClientSystem.py:9: in <module>
    from ru.hse.client.Client import Client
src/ru/hse/client/Client.py:2: in <module>
    from ru.hse.OperationResponse import OperationResponse
src/ru/hse/OperationResponse.py:5: in <module>
    import javaobj
E   ModuleNotFoundError: No module named 'javaobj'
___ ERROR collecting tests/ru/hse/client/TestServerlessAccountManagerAuth.py ___
ImportError while importing test module '/tmp/hw6-original-f5qxntsk/tests/ru/hse/client/TestServerlessAccountManagerAuth.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:5: in <module>
    from ru.hse.Account import Account
src/ru/hse/Account.py:4: in <module>
    from ru.hse.IAccountDataSource import IAccountDataSource
src/ru/hse/IAccountDataSource.py:3: in <module>
    from ru.hse.OperationResponse import OperationResponse
src/ru/hse/OperationResponse.py:5: in <module>
    import javaobj
E   ModuleNotFoundError: No module named 'javaobj'
___ ERROR collecting tests/ru/hse/client/TestServerlessAccountModuleData.py ____
ImportError while importing test module '/tmp/hw6-original-f5qxntsk/tests/ru/hse/client/TestServerlessAccountModuleData.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/ru/hse/client/TestServerlessAccountModuleData.py:6: in <module>
    from ru.hse.Account import Account
src/ru/hse/Account.py:4: in <module>
    from ru.hse.IAccountDataSource import IAccountDataSource
src/ru/hse/IAccountDataSource.py:3: in <module>
    from ru.hse.OperationResponse import OperationResponse
src/ru/hse/OperationResponse.py:5: in <module>
    import javaobj
E   ModuleNotFoundError: No module named 'javaobj'
_ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationAuth.py __
ImportError while importing test module '/tmp/hw6-original-f5qxntsk/tests/ru/hse/client/TestServerlessClientIntegrationAuth.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:6: in <module>
    from ru.hse.Account import Account
src/ru/hse/Account.py:4: in <module>
    from ru.hse.IAccountDataSource import IAccountDataSource
src/ru/hse/IAccountDataSource.py:3: in <module>
    from ru.hse.OperationResponse import OperationResponse
src/ru/hse/OperationResponse.py:5: in <module>
    import javaobj
E   ModuleNotFoundError: No module named 'javaobj'
_ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationData.py __
ImportError while importing test module '/tmp/hw6-original-f5qxntsk/tests/ru/hse/client/TestServerlessClientIntegrationData.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/lib/python3.13/importlib/__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/ru/hse/client/TestServerlessClientIntegrationData.py:6: in <module>
    from ru.hse.client.Client import Client
src/ru/hse/client/Client.py:2: in <module>
    from ru.hse.OperationResponse import OperationResponse
src/ru/hse/OperationResponse.py:5: in <module>
    import javaobj
E   ModuleNotFoundError: No module named 'javaobj'
=========================== short test summary info ============================
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessAccountModuleData.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!! Interrupted: 5 errors during collection !!!!!!!!!!!!!!!!!!!!
5 errors in 0.24s
````

### 08 Vulture tests (diagnostic)

Command: `vulture tests`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'vulture'
````

### 09 Bandit tests (diagnostic)

Command: `bandit -r tests`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'bandit'
````

## After: corrected code

| Step | Exit code | Status |
|---|---:|---|
| 01 Black | 1 | FAIL |
| 02 Flake8 | 1 | FAIL |
| 03 Cognitive complexity | 1 | FAIL |
| 04 Pyrefly | 127 | FAIL |
| 05 Vulture | 127 | FAIL |
| 06 Bandit | 127 | FAIL |
| 07 Pytest | 0 | PASS |
| 08 Vulture tests (diagnostic) | 127 | FAIL |
| 09 Bandit tests (diagnostic) | 127 | FAIL |

### 01 Black

Command: `/opt/pyvenv/bin/python -m black --check --diff src`

Exit code: **1**

````text
/opt/pyvenv/bin/python: No module named black
````

### 02 Flake8

Command: `/opt/pyvenv/bin/python -m flake8 src --extend-ignore=CCR001`

Exit code: **1**

````text
/opt/pyvenv/bin/python: No module named flake8
````

### 03 Cognitive complexity

Command: `/opt/pyvenv/bin/python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

Exit code: **1**

````text
/opt/pyvenv/bin/python: No module named flake8
````

### 04 Pyrefly

Command: `pyrefly check`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'pyrefly'
````

### 05 Vulture

Command: `vulture src vulture_whitelist.py`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'vulture'
````

### 06 Bandit

Command: `bandit -r src`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'bandit'
````

### 07 Pytest

Command: `/opt/pyvenv/bin/python -m pytest -q`

Exit code: **0**

````text
........................................................................ [ 77%]
.....................                                                    [100%]
93 passed in 6.41s
````

### 08 Vulture tests (diagnostic)

Command: `vulture tests`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'vulture'
````

### 09 Bandit tests (diagnostic)

Command: `bandit -r tests`

Exit code: **127**

````text
[Errno 2] No such file or directory: 'bandit'
````

## Final verdict

FAIL: 01 Black, 02 Flake8, 03 Cognitive complexity, 04 Pyrefly, 05 Vulture, 06 Bandit, 08 Vulture tests (diagnostic), 09 Bandit tests (diagnostic)

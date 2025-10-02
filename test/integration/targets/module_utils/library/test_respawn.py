#!/usr/bin/python

from __future__ import annotations


from ansible.module_utils.basic import AnsibleModule
from ansible.module_utils.common.respawn import has_respawned, probe_interpreters_for_module, respawn_module

HAS_PSUTILS = True

try:
    import psutil
except ImportError:
    HAS_PSUTILS = False


def main():
    module = AnsibleModule(argument_spec={})

    if not HAS_PSUTILS:
        system_interpreters = ['/usr/bin/python3', '/usr/bin/python']

        interpreter = probe_interpreters_for_module(system_interpreters, module_names=['psutil',])

        if not interpreter or has_respawned():
            module.fail_json(f'unable to find psutil; tried {system_interpreters}')

        respawn_module(interpreter)

    _dummy = psutil.version_info

    module.exit_json(changed=True)


if __name__ == "__main__":
    main()

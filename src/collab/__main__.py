import os
import sys
import subprocess


print("Welcome to collab")

SUPPORTED_COMMANDS = {"pom": "To validate and generate the Page Object Classes. use - 'collab pom help' for more help",
                      "help": "To show the available command"}


def print_global_help():
    print("Supported commands: \n\tcommand - description ")

    for k, v in SUPPORTED_COMMANDS.items():
        print("\t{} - {}".format(k, v))


cmd_args = sys.argv[1:]
valid_commands = SUPPORTED_COMMANDS
if len(cmd_args) > 0 and cmd_args[0] in valid_commands.keys():
    operation = cmd_args[0]
    if operation == "help":
        print_global_help()
    if operation == "pom":
        print("-: pom generation :- ")
        subprocess.run('python ../../collab/ui/utils/pom_generator ' + "".join(cmd_args[1:]))
        # execute(cmd_args[1:])
        print("-: --------------------------- :- ")
else:
    print("Invalid command passed.")
    print_global_help()

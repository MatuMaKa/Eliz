import argparse

from eliz import __version__

def main() -> None:
    parser = argparse.ArgumentParser(prog="eliz", description="Eliz - A programming language combining Java and Python features.")
    parser.add_argument(
        "--version",
        action="version",
        version=f"Eliz {__version__}"
    )

    subparsers = parser.add_subparsers(dest="command")

    init_parser = subparsers.add_parser("init", help="Create a new Eliz project.")
    init_parser.add_argument("project_name", type=str, help="Name of the new Eliz project.")

    run_parser = subparsers.add_parser("run", help="Run an Eliz project or source file.")
    run_parser.add_argument("file", type=str, help="Path to the Eliz source file to run.")

    check_parser = subparsers.add_parser("check", help="Check code for errors.")
    check_parser.add_argument("file", type=str, help="Path to the Eliz source file to check.")

    subparsers.add_parser("version", help="Display the version of Eliz.")
    subparsers.add_parser("update", help="Update Eliz to the latest version.")
    subparsers.add_parser("help", help="Display help information.")

    args = parser.parse_args()

    if args.command == "init":
        print(f"Initializing Eliz project: {args.project_name or 'current directory'}")
        print("Project initialization is not yet implemented.")
    elif args.command == "run":
        print(f"Running: {args.file}")
        print("The Eliz Interpreter is not yet implemented.")
    elif args.command == "check":
        print(f"Checking: {args.file}")
        print("Code checking is not yet implemented.")
    elif args.command == "version":
        print(f"Eliz {__version__}")
    elif args.command == "update":
        print("Updating Eliz to the latest version.")
        print("Update functionality is not yet implemented.")
    elif args.command == "help":
        parser.print_help()
    elif args.command is None:
        parser.print_help()

# Eliz COMMANDS
# eliz init - sets up the directory ?
# eliz run - runs the code ?
# eliz check - checks for errors ?
# eliz version - returns the version of the program ?
# eliz help - sends you the guide to eliz
# eliz update - update the program
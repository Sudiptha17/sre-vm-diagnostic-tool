from azure_deploy import deploy_azure_vm, teardown_azure_resources
from diagnostics import run_diagnostics_workflow
from log_parser import run_log_parser_workflow


def show_menu() -> None:
    print("\n========== SRE Diagnostic & VM Deployment Tool ==========")
    print("1. Run local system diagnostics")
    print("2. Parse a log file")
    print("3. Deploy Azure VM")
    print("4. Teardown Azure resources")
    print("5. Exit")
    print("========================================================")


def main() -> None:
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            run_diagnostics_workflow()
        elif choice == "2":
            run_log_parser_workflow()
        elif choice == "3":
            deploy_azure_vm()
        elif choice == "4":
            teardown_azure_resources()
        elif choice == "5":
            print("Exiting tool. Goodbye.")
            break
        else:
            print("Invalid choice. Please choose 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()
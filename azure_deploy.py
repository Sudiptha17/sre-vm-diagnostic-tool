import subprocess
from pathlib import Path


SCRIPTS_DIR = Path("scripts")


def run_script(script_name: str) -> None:
    """
    Runs a Bash script from the scripts folder.
    """
    script_path = SCRIPTS_DIR / script_name

    if not script_path.exists():
        print(f"Script not found: {script_path}")
        return

    try:
        result = subprocess.run(
            ["bash", str(script_path)],
            capture_output=False,
            text=True,
            check=False
        )

        if result.returncode == 0:
            print(f"\n{script_name} completed successfully.")
        else:
            print(f"\n{script_name} finished with errors. Exit code: {result.returncode}")

    except Exception as error:
        print(f"Error running script {script_name}: {error}")


def deploy_azure_vm() -> None:
    """
    Deploys a low-cost Azure VM using Azure CLI through a Bash script.
    """
    print("\nStarting Azure VM deployment...")
    print("This uses an available low-cost B-series VM, Standard HDD, and auto-shutdown.")
    run_script("deploy_vm.sh")


def teardown_azure_resources() -> None:
    """
    Deletes the Azure resource group to prevent cost overruns.
    """
    confirm = input(
        "This will delete the Azure project resource group. Type DELETE to continue: "
    )

    if confirm == "DELETE":
        run_script("teardown.sh")
    else:
        print("Teardown cancelled.")
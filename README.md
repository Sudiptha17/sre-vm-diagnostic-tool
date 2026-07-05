# SRE Diagnostic & Automated VM Deployment Tool

## Project Overview

This project is an individual SRE automation tool built with Python, Bash, Linux CLI diagnostics, Git, and Azure CLI.

The tool provides an interactive terminal menu that allows an operator to:

1. Run local system diagnostics.
2. Parse log files and calculate error frequencies.
3. Deploy a low-cost Azure virtual machine.
4. Tear down Azure resources to prevent cost overruns.

The goal of the project is to demonstrate core Site Reliability Engineering workflows, including diagnostics, automation, infrastructure provisioning, and cleanup routines.

---

## Required Technologies Used

- Python
- Bash
- Linux/macOS CLI commands
- Git
- Azure CLI
- Azure Virtual Machines
- Azure Resource Groups
- Standard HDD managed disks
- Auto-shutdown policy

---

## Project Structure

```text
sre-vm-diagnostic-tool/
├── main.py
├── diagnostics.py
├── log_parser.py
├── azure_deploy.py
├── requirements.txt
├── README.md
├── logs/
│   └── sample.log
├── reports/
│   └── diagnostics_*.json
└── scripts/
    ├── deploy_vm.sh
    └── teardown.sh
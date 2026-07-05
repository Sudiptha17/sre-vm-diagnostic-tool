#!/usr/bin/env bash

set -euo pipefail

RG_NAME="rg-sre-project-demo"
LOCATION="australiaeast"
VM_NAME="vm-sre-demo"
ADMIN_USER="azureuser"
VM_SIZE="Standard_B1s"
IMAGE="Ubuntu2404"
OS_DISK_SKU="Standard_LRS"

echo "Checking Azure login..."
az account show > /dev/null

echo "Creating resource group..."
az group create \
  --name "$RG_NAME" \
  --location "$LOCATION"

echo "Creating zero-cost/free-tier aligned VM..."
az vm create \
  --resource-group "$RG_NAME" \
  --name "$VM_NAME" \
  --image "$IMAGE" \
  --size "$VM_SIZE" \
  --admin-username "$ADMIN_USER" \
  --generate-ssh-keys \
  --storage-sku "$OS_DISK_SKU" \
  --public-ip-sku Basic \
  --output table

echo "Opening SSH port for administration..."
az vm open-port \
  --resource-group "$RG_NAME" \
  --name "$VM_NAME" \
  --port 22

echo "Configuring auto-shutdown at 18:00 UTC..."
az vm auto-shutdown \
  --resource-group "$RG_NAME" \
  --name "$VM_NAME" \
  --time 1800

echo "Deployment complete."
echo "Resource group: $RG_NAME"
echo "VM name: $VM_NAME"
echo "VM size: $VM_SIZE"
echo "Disk SKU: $OS_DISK_SKU"
echo "Auto-shutdown: 18:00 UTC"
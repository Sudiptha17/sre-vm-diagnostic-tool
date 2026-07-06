#!/usr/bin/env bash

set -euo pipefail

RG_NAME="rg-sre-project-demo"
LOCATION="australiaeast"
VM_NAME="vm-sre-demo"
ADMIN_USER="azureuser"
VM_SIZE="Standard_B2ats_v2"
IMAGE="Ubuntu2404"
OS_DISK_SKU="Standard_LRS"

echo "Checking Azure login..."
az account show > /dev/null

echo "Creating resource group..."
az group create \
  --name "$RG_NAME" \
  --location "$LOCATION"

echo "Creating low-cost Azure B-series VM..."
az vm create \
  --resource-group "$RG_NAME" \
  --name "$VM_NAME" \
  --image "$IMAGE" \
  --size "$VM_SIZE" \
  --admin-username "$ADMIN_USER" \
  --generate-ssh-keys \
  --storage-sku "$OS_DISK_SKU" \
  --public-ip-address "" \
  --output table

echo "VM created without a public IP for cost and security safety."

echo "Configuring auto-shutdown at 18:00 UTC..."
if az vm auto-shutdown \
  --resource-group "$RG_NAME" \
  --name "$VM_NAME" \
  --time 1800; then
  echo "Auto-shutdown configured successfully."
else
  echo "WARNING: Auto-shutdown is not supported in this region for this subscription."
  echo "Continuing because teardown.sh is available for cleanup."
fi

echo "Deployment complete."
echo "Resource group: $RG_NAME"
echo "VM name: $VM_NAME"
echo "VM size: $VM_SIZE"
echo "Disk SKU: $OS_DISK_SKU"
echo "Auto-shutdown: attempted at 18:00 UTC"
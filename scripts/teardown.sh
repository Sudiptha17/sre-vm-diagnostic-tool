#!/usr/bin/env bash

set -euo pipefail

RG_NAME="rg-sre-project-demo"

echo "Deleting resource group: $RG_NAME"
az group delete \
  --name "$RG_NAME" \
  --yes \
  --no-wait

echo "Teardown started. Azure will delete resources in the background."
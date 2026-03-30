#!/usr/bin/env bash
# install.sh — installs dummy-service as a systemd unit
# Run as root: sudo ./endless.sh

set -euo pipefail

SERVICE_FILE="$(dirname "$(realpath "$0")")/dummy-service.service"
TARGET="/etc/systemd/system/dummy-service.service"
LOG_DIR="/var/log/dummy-service"

if [[ $EUID -ne 0 ]]; then
    echo "ERROR: run this script as root (sudo $0)" >&2
    exit 1
fi

# Create log directory
mkdir -p "$LOG_DIR"
chmod 750 "$LOG_DIR"

# Copy and enable the unit
cp "$SERVICE_FILE" "$TARGET"
systemctl daemon-reload
systemctl enable dummy-service
systemctl start dummy-service

echo ""
echo "dummy-service installed and started."
echo ""
echo "Useful commands:"
echo "  systemctl status  dummy-service"
echo "  systemctl stop    dummy-service"
echo "  systemctl start   dummy-service"
echo "  journalctl -u     dummy-service -f"
echo "  tail -f           $LOG_DIR/service.log"

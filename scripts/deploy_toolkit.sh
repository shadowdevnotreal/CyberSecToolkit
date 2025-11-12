#!/bin/bash
# CyberSecToolKit Cloud Deployment Script
# Automates deployment across AWS, GCP, and Azure

set -e  # Exit on error

echo "[+] ========================================"
echo "[+] CyberSecToolKit - Cloud Deployment"
echo "[+] ========================================"
echo

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

log() {
    echo -e "${GREEN}[+]${NC} $1"
}

error() {
    echo -e "${RED}[-]${NC} $1"
}

warn() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Check if Terraform is installed
if ! command -v terraform &> /dev/null; then
    error "Terraform not found. Please install Terraform first."
    exit 1
fi

# Check if jq is installed
if ! command -v jq &> /dev/null; then
    error "jq not found. Please install jq for JSON processing."
    exit 1
fi

# Navigate to terraform directory
cd "$(dirname "$0")/../terraform" || exit 1

log "Initializing Terraform..."
terraform init

log "Planning deployment..."
terraform plan -out=tfplan

# Ask for confirmation
echo
warn "This will deploy CyberSecToolKit to cloud providers."
read -p "Continue with deployment? (yes/no): " confirm

if [[ "$confirm" != "yes" ]]; then
    error "Deployment cancelled"
    exit 1
fi

log "Applying Terraform configuration..."
terraform apply tfplan

log "Retrieving deployment information..."

# Get outputs
AWS_IP=$(terraform output -json | jq -r '.aws_public_ip.value // empty')
GCP_IP=$(terraform output -json | jq -r '.gcp_public_ip.value // empty')
AZURE_IP=$(terraform output -json | jq -r '.azure_public_ip.value // empty')

log "Deployment complete!"
echo
echo "========================================"
echo "Deployment Summary:"
echo "========================================"
[[ -n "$AWS_IP" ]] && echo "AWS Instance IP:   $AWS_IP"
[[ -n "$GCP_IP" ]] && echo "GCP Instance IP:   $GCP_IP"
[[ -n "$AZURE_IP" ]] && echo "Azure Instance IP: $AZURE_IP"
echo "========================================"
echo

# Optional: Configure and deploy CyberSecToolKit on nodes
read -p "Deploy CyberSecToolKit software to nodes? (yes/no): " deploy_software

if [[ "$deploy_software" == "yes" ]]; then
    log "Deploying CyberSecToolKit software to cloud nodes..."

    # Deployment commands
    DEPLOY_COMMANDS="
        sudo apt-get update &&
        sudo apt-get install -y python3 python3-pip git docker.io nmap &&
        git clone https://github.com/yourusername/CyberSecToolKit.git /opt/cybertoolkit &&
        cd /opt/cybertoolkit &&
        sudo pip3 install -r requirements.txt &&
        sudo docker build -t cybertoolkit . &&
        sudo docker run -d -p 5000:5000 --name cybertoolkit cybertoolkit
    "

    # Deploy to AWS
    if [[ -n "$AWS_IP" ]]; then
        log "Deploying to AWS node ($AWS_IP)..."
        ssh -o StrictHostKeyChecking=no -i ~/.ssh/cybertoolkit-key.pem ubuntu@"$AWS_IP" "$DEPLOY_COMMANDS" || warn "AWS deployment failed"
    fi

    # Deploy to GCP
    if [[ -n "$GCP_IP" ]]; then
        log "Deploying to GCP node ($GCP_IP)..."
        ssh -o StrictHostKeyChecking=no user@"$GCP_IP" "$DEPLOY_COMMANDS" || warn "GCP deployment failed"
    fi

    # Deploy to Azure
    if [[ -n "$AZURE_IP" ]]; then
        log "Deploying to Azure node ($AZURE_IP)..."
        ssh -o StrictHostKeyChecking=no adminuser@"$AZURE_IP" "$DEPLOY_COMMANDS" || warn "Azure deployment failed"
    fi

    log "Software deployment complete!"
fi

# Save deployment info
DEPLOY_INFO_FILE="../logs/deployment_info.json"
mkdir -p ../logs

cat > "$DEPLOY_INFO_FILE" <<EOF
{
  "deployment_timestamp": "$(date -u +"%Y-%m-%dT%H:%M:%SZ")",
  "aws_ip": "$AWS_IP",
  "gcp_ip": "$GCP_IP",
  "azure_ip": "$AZURE_IP",
  "terraform_outputs": $(terraform output -json)
}
EOF

log "Deployment information saved to $DEPLOY_INFO_FILE"

echo
echo "========================================"
echo "Access your CyberSecToolKit instances:"
echo "========================================"
[[ -n "$AWS_IP" ]] && echo "AWS:   http://$AWS_IP:5000"
[[ -n "$GCP_IP" ]] && echo "GCP:   http://$GCP_IP:5000"
[[ -n "$AZURE_IP" ]] && echo "Azure: http://$AZURE_IP:5000"
echo "========================================"
echo
log "Deployment complete! 🎉"

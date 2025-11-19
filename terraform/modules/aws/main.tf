# AWS Module for CyberSecToolKit

# Data source for latest Ubuntu AMI
data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"] # Canonical

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-focal-20.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# Security Group for Offensive Security Toolkit
resource "aws_security_group" "cybertoolkit_sg" {
  name        = "${var.project_name}-sg"
  description = "Security group for CyberSecToolKit - Offensive Security Platform"

  # SSH access - IMPORTANT: Customize allowed_ssh_cidrs to restrict to your IP
  ingress {
    description = "SSH access - Restrict to authorized IPs"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = var.allowed_ssh_cidrs
  }

  # Web interface (Flask dashboard)
  ingress {
    description = "Web Dashboard - Port 5000"
    from_port   = 5000
    to_port     = 5000
    protocol    = "tcp"
    cidr_blocks = var.allowed_web_cidrs
  }

  # HTTP - For web services and testing
  ingress {
    description = "HTTP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = var.allowed_web_cidrs
  }

  # HTTPS - For secure web services
  ingress {
    description = "HTTPS"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = var.allowed_web_cidrs
  }

  # Outbound traffic - Required for offensive operations, package updates, API calls
  egress {
    description = "All outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name    = "${var.project_name}-sg"
    Project = var.project_name
    Purpose = "Offensive Security Toolkit"
  }
}

# EC2 Instance
resource "aws_instance" "cybertoolkit" {
  ami           = data.aws_ami.ubuntu.id
  instance_type = var.instance_type
  key_name      = var.key_name

  vpc_security_group_ids = [aws_security_group.cybertoolkit_sg.id]

  user_data = <<-EOF
              #!/bin/bash
              apt-get update
              apt-get install -y python3 python3-pip git docker.io nmap

              # Clone repository (update with your repo URL)
              # git clone https://github.com/yourusername/CyberSecToolKit.git /opt/cybertoolkit
              # cd /opt/cybertoolkit
              # pip3 install -r requirements.txt

              # Start Docker service
              systemctl start docker
              systemctl enable docker

              echo "CyberSecToolKit installation complete" > /var/log/cybertoolkit-install.log
              EOF

  tags = {
    Name    = "${var.project_name}-instance"
    Project = var.project_name
  }
}

# Elastic IP
resource "aws_eip" "cybertoolkit_eip" {
  instance = aws_instance.cybertoolkit.id
  domain   = "vpc"

  tags = {
    Name    = "${var.project_name}-eip"
    Project = var.project_name
  }
}

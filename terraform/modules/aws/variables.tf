# AWS Module Variables

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.medium"
}

variable "key_name" {
  description = "SSH key pair name"
  type        = string
}

variable "project_name" {
  description = "Project name for resource tagging"
  type        = string
}

variable "allowed_ssh_cidrs" {
  description = "CIDR blocks allowed to SSH to the instance. IMPORTANT: Restrict to your IP for security"
  type        = list(string)
  default     = ["0.0.0.0/0"]  # WARNING: Change this to your IP range!
}

variable "allowed_web_cidrs" {
  description = "CIDR blocks allowed to access web interface"
  type        = list(string)
  default     = ["0.0.0.0/0"]  # Restrict to authorized IPs in production
}

variable "machine_type" {
  type    = string
  default = "n1-standard-2"
}

variable "project_id" {
  type = string
}

variable "project_name" {
  type = string
}

variable "region" {
  type    = string
  default = "us-west1"
}

variable "allowed_source_ranges" {
  description = "CIDR blocks allowed to access the instance. IMPORTANT: Restrict to your IP for security"
  type        = list(string)
  default     = ["0.0.0.0/0"]  # WARNING: Change this to your IP range!
}

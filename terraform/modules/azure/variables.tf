variable "vm_size" {
  type    = string
  default = "Standard_B2s"
}

variable "resource_group" {
  type = string
}

variable "project_name" {
  type = string
}

variable "location" {
  type    = string
  default = "West US 2"
}

variable "allowed_source_addresses" {
  description = "IP addresses allowed to access the instance. IMPORTANT: Restrict to your IP for security"
  type        = list(string)
  default     = ["0.0.0.0/0"]  # WARNING: Change this to your IP address!
}

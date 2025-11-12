# Terraform Variables for CyberSecToolKit Deployment

variable "project_name" {
  description = "Name of the project"
  type        = string
  default     = "cybersectoolkit"
}

# AWS Variables
variable "aws_region" {
  description = "AWS region for deployment"
  type        = string
  default     = "us-west-2"
}

variable "aws_instance_type" {
  description = "AWS EC2 instance type"
  type        = string
  default     = "t3.medium"
}

variable "aws_key_name" {
  description = "AWS SSH key pair name"
  type        = string
  default     = "cybertoolkit-key"
}

# GCP Variables
variable "gcp_project_id" {
  description = "GCP project ID"
  type        = string
  default     = "cybertoolkit-project"
}

variable "gcp_region" {
  description = "GCP region for deployment"
  type        = string
  default     = "us-west1"
}

variable "gcp_machine_type" {
  description = "GCP machine type"
  type        = string
  default     = "n1-standard-2"
}

# Azure Variables
variable "azure_resource_group" {
  description = "Azure resource group name"
  type        = string
  default     = "cybertoolkit-rg"
}

variable "azure_vm_size" {
  description = "Azure VM size"
  type        = string
  default     = "Standard_B2s"
}

variable "azure_location" {
  description = "Azure location for deployment"
  type        = string
  default     = "West US 2"
}

# Main Terraform Configuration for CyberSecToolKit
# Multi-cloud deployment across AWS, GCP, and Azure

terraform {
  required_version = ">= 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.0"
    }
  }
}

# AWS Provider Configuration
provider "aws" {
  region = var.aws_region
}

# GCP Provider Configuration
provider "google" {
  project = var.gcp_project_id
  region  = var.gcp_region
}

# Azure Provider Configuration
provider "azurerm" {
  features {}
}

# AWS Module
module "aws" {
  source        = "./modules/aws"
  instance_type = var.aws_instance_type
  key_name      = var.aws_key_name
  project_name  = var.project_name
}

# GCP Module
module "gcp" {
  source       = "./modules/gcp"
  machine_type = var.gcp_machine_type
  project_id   = var.gcp_project_id
  project_name = var.project_name
}

# Azure Module
module "azure" {
  source         = "./modules/azure"
  vm_size        = var.azure_vm_size
  resource_group = var.azure_resource_group
  project_name   = var.project_name
}

# Outputs
output "aws_public_ip" {
  description = "Public IP of AWS instance"
  value       = module.aws.instance_public_ip
}

output "gcp_public_ip" {
  description = "Public IP of GCP instance"
  value       = module.gcp.instance_public_ip
}

output "azure_public_ip" {
  description = "Public IP of Azure instance"
  value       = module.azure.instance_public_ip
}

output "deployment_summary" {
  description = "Summary of deployed resources"
  value = {
    aws_instance_id    = module.aws.instance_id
    aws_public_ip      = module.aws.instance_public_ip
    gcp_instance_name  = module.gcp.instance_name
    gcp_public_ip      = module.gcp.instance_public_ip
    azure_vm_name      = module.azure.vm_name
    azure_public_ip    = module.azure.instance_public_ip
  }
}

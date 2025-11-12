# AWS Module Outputs

output "instance_id" {
  description = "ID of the EC2 instance"
  value       = aws_instance.cybertoolkit.id
}

output "instance_public_ip" {
  description = "Public IP address of the EC2 instance"
  value       = aws_eip.cybertoolkit_eip.public_ip
}

output "security_group_id" {
  description = "ID of the security group"
  value       = aws_security_group.cybertoolkit_sg.id
}

output "vm_name" {
  value = azurerm_linux_virtual_machine.cybertoolkit_vm.name
}

output "instance_public_ip" {
  value = azurerm_public_ip.cybertoolkit_public_ip.ip_address
}

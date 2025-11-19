# Azure Module for CyberSecToolKit
# TODO: Complete Azure configuration

resource "azurerm_resource_group" "cybertoolkit_rg" {
  name     = var.resource_group
  location = var.location
}

resource "azurerm_virtual_network" "cybertoolkit_vnet" {
  name                = "${var.project_name}-vnet"
  address_space       = ["10.0.0.0/16"]
  location            = azurerm_resource_group.cybertoolkit_rg.location
  resource_group_name = azurerm_resource_group.cybertoolkit_rg.name
}

resource "azurerm_subnet" "cybertoolkit_subnet" {
  name                 = "${var.project_name}-subnet"
  resource_group_name  = azurerm_resource_group.cybertoolkit_rg.name
  virtual_network_name = azurerm_virtual_network.cybertoolkit_vnet.name
  address_prefixes     = ["10.0.1.0/24"]
}

resource "azurerm_public_ip" "cybertoolkit_public_ip" {
  name                = "${var.project_name}-public-ip"
  location            = azurerm_resource_group.cybertoolkit_rg.location
  resource_group_name = azurerm_resource_group.cybertoolkit_rg.name
  allocation_method   = "Static"
}

# Network Security Group for Offensive Security Toolkit
resource "azurerm_network_security_group" "cybertoolkit_nsg" {
  name                = "${var.project_name}-nsg"
  location            = azurerm_resource_group.cybertoolkit_rg.location
  resource_group_name = azurerm_resource_group.cybertoolkit_rg.name

  # SSH access - IMPORTANT: Customize allowed_source_addresses to restrict to your IP
  security_rule {
    name                       = "SSH"
    priority                   = 1001
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefixes    = var.allowed_source_addresses
    destination_address_prefix = "*"
  }

  # Web Dashboard (Port 5000)
  security_rule {
    name                       = "WebDashboard"
    priority                   = 1002
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "5000"
    source_address_prefixes    = var.allowed_source_addresses
    destination_address_prefix = "*"
  }

  # HTTP
  security_rule {
    name                       = "HTTP"
    priority                   = 1003
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "80"
    source_address_prefixes    = var.allowed_source_addresses
    destination_address_prefix = "*"
  }

  # HTTPS
  security_rule {
    name                       = "HTTPS"
    priority                   = 1004
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "443"
    source_address_prefixes    = var.allowed_source_addresses
    destination_address_prefix = "*"
  }

  tags = {
    Project = var.project_name
    Purpose = "Offensive Security Toolkit"
  }
}

resource "azurerm_network_interface" "cybertoolkit_nic" {
  name                = "${var.project_name}-nic"
  location            = azurerm_resource_group.cybertoolkit_rg.location
  resource_group_name = azurerm_resource_group.cybertoolkit_rg.name

  ip_configuration {
    name                          = "internal"
    subnet_id                     = azurerm_subnet.cybertoolkit_subnet.id
    private_ip_address_allocation = "Dynamic"
    public_ip_address_id          = azurerm_public_ip.cybertoolkit_public_ip.id
  }
}

# Associate NSG with network interface
resource "azurerm_network_interface_security_group_association" "cybertoolkit_nsg_assoc" {
  network_interface_id      = azurerm_network_interface.cybertoolkit_nic.id
  network_security_group_id = azurerm_network_security_group.cybertoolkit_nsg.id
}

resource "azurerm_linux_virtual_machine" "cybertoolkit_vm" {
  name                = "${var.project_name}-vm"
  resource_group_name = azurerm_resource_group.cybertoolkit_rg.name
  location            = azurerm_resource_group.cybertoolkit_rg.location
  size                = var.vm_size
  admin_username      = "adminuser"

  network_interface_ids = [
    azurerm_network_interface.cybertoolkit_nic.id,
  ]

  admin_ssh_key {
    username   = "adminuser"
    public_key = file("~/.ssh/id_rsa.pub")
  }

  os_disk {
    caching              = "ReadWrite"
    storage_account_type = "Standard_LRS"
  }

  source_image_reference {
    publisher = "Canonical"
    offer     = "UbuntuServer"
    sku       = "20.04-LTS"
    version   = "latest"
  }
}

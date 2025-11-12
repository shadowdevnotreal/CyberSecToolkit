# GCP Module for CyberSecToolKit
# TODO: Complete GCP configuration

resource "google_compute_instance" "cybertoolkit" {
  name         = "${var.project_name}-instance"
  machine_type = var.machine_type
  zone         = "${var.region}-a"

  boot_disk {
    initialize_params {
      image = "ubuntu-os-cloud/ubuntu-2004-lts"
    }
  }

  network_interface {
    network = "default"
    access_config {
      // Ephemeral public IP
    }
  }

  metadata_startup_script = <<-EOF
    #!/bin/bash
    apt-get update
    apt-get install -y python3 python3-pip git docker.io nmap
  EOF

  tags = ["cybertoolkit", "http-server", "https-server"]
}

resource "google_compute_firewall" "cybertoolkit_firewall" {
  name    = "${var.project_name}-firewall"
  network = "default"

  allow {
    protocol = "tcp"
    ports    = ["22", "80", "443", "5000"]
  }

  source_ranges = ["0.0.0.0/0"]
  target_tags   = ["cybertoolkit"]
}

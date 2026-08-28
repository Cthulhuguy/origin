terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0.0"
    }
  }
}

provider "docker" {}

resource "docker_container" "my_api" {
  name  = "automated-api"
  image = "simple-web-api:latest"
  ports {
    internal = 8000
    external = 8080
  }
}

provider "aws" {
  region = "us-east-1" 
}

resource "aws_ecr_repository" "app_repo" {
  name                 = "danilagsi_devops"
  image_tag_mutability = "MUTABLE"
  force_delete         = true # Чтобы легко удалить после тестов
}

output "ecr_repository_url" {
  value = aws_ecr_repository.app_repo.repository_url
}

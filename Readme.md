# End-to-End CI/CD Pipeline & Cloud Infrastructure on AWS

Демонстрационный DevOps-проект, реализующий полный цикл автоматической сборки, контейнеризации и непрерывной доставки (CI/CD) веб-микросервиса в облачную инфраструктуру AWS с использованием подхода **Infrastructure as Code (IaC)**.

## 🏗 Архитектура проекта

```text
[Developer] ──(git push)──> [GitHub Actions CI/CD]
                                    │
                        (1. Build & Push Docker Image)
                                    ▼
                             [Amazon ECR]
                                    │
                        (2. Force New Deployment)
                                    ▼
[Users] ──(HTTP:80)──> [Application Load Balancer (ALB)]
                                    │
                       (Multi-AZ VPC & Security Groups)
                                    ▼
                     [Amazon ECS Fargate (Containers)]
```

## 🛠 Технологический стек
* **Приложение:** Python 3.12, Flask
* **Контейнеризация:** Docker (`python:3.12-slim`), Amazon ECR
* **CI/CD:** GitHub Actions (автоматическая сборка образа, публикация в реестр и обновление сервиса без простоя)
* **Infrastructure as Code (IaC):** Terraform
* **Облако (AWS):**
  * **Сеть:** Custom VPC (`10.0.0.0/16`), две публичные подсети в разных зонах доступности (`us-east-1a`, `us-east-1b`), Internet Gateway, Route Tables.
  * **Безопасность:** Security Groups (трафик на порт контейнера `8080` разрешён строго от балансировщика нагрузки), IAM Roles & Policies по принципу минимальных привилегий, GitHub Secrets.
  * **Вычисления и балансировка:** Application Load Balancer (ALB), Target Group с проверкой здоровья (Health Checks), Amazon ECS (Fargate).

## 📂 Структура репозитория

```text
.
├── .github/
│   └── workflows/
│       └── deploy.yml       # Пайплайн сборки и деплоя в AWS
├── terraform/
│   └── main.tf              # Описание всей облачной инфраструктуры AWS
├── app.py                   # Исходный код микросервиса на Flask
├── Dockerfile               # Инструкция сборки Docker-образа
├── requirements.txt         # Зависимости Python
└── README.md                # Документация проекта
```

## 🚀 Инструкция по развёртыванию

### 1. Подготовка инфраструктуры (Terraform)
Авторизуйтесь в AWS через переменные окружения и разверните облачные ресурсы:

```bash
export AWS_ACCESS_KEY_ID="your_access_key"
export AWS_SECRET_ACCESS_KEY="your_secret_key"
export AWS_DEFAULT_REGION="us-east-1"

cd terraform
terraform init
terraform apply -auto-approve
```
После завершения Terraform выведет постоянный DNS-адрес балансировщика (`alb_url`).

### 2. Настройка CI/CD (GitHub Actions)
В настройках репозитория на GitHub (**Settings -> Secrets and variables -> Actions**) добавьте два секрета:
* `AWS_ACCESS_KEY_ID`
* `AWS_SECRET_ACCESS_KEY`

При каждом `git push` в ветку `main` GitHub Actions автоматически:
1. Собирает новый Docker-образ.
2. Загружает его в приватный реестр **Amazon ECR**.
3. Инициирует обновление контейнеров в **Amazon ECS** (`--force-new-deployment`), после чего изменения становятся доступны пользователям по адресу балансировщика.

### 3. Удаление инфраструктуры
Чтобы остановить тарификацию облачных ресурсов после завершения работы, удалите все созданные компоненты одной командой:

```bash
cd terraform
terraform destroy -auto-approve
```

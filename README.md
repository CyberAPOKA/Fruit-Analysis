# Fruit Analysis

Monorepo com frontend React, API Laravel e serviço de visão Python (FastAPI).

## Pré-requisitos

- [Docker](https://www.docker.com/) e Docker Compose

## Subir o projeto

Na raiz do repositório:

```bash
docker compose up -d --build
```

Na primeira execução, o build pode demorar alguns minutos (principalmente o serviço Python).

## URLs

| Serviço   | URL                      |
|-----------|--------------------------|
| Frontend  | http://127.0.0.1:9000    |
| API       | http://127.0.0.1:9001    |
| Vision AI | http://127.0.0.1:9002    |
| MySQL     | `127.0.0.1:9003` (externo) |

Credenciais MySQL: banco `fruit_ai`, usuário `fruit_ai`, senha `secret`.

## Comandos úteis

```bash
# Ver logs
docker compose logs -f

# Parar tudo
docker compose down
```

## Laravel (dentro do container)

Entrar no container da API:

```bash
docker compose exec fruit-ai-api bash
```

Exemplos de comandos dentro do container:

```bash
php artisan migrate
php artisan migrate:fresh --seed
php artisan make:controller FruitController
php artisan route:list
php artisan tinker
php artisan cache:clear
composer install
```

# Fruit Analysis

Monorepo com frontend React, API Laravel e serviço de visão Python (FastAPI).

Utilizando uma foto, o sistema reconhece a fruta e seu estado (verde, madura, podre, etc.) por meio de inteligência artificial com Python.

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
| Vision AI   | http://127.0.0.1:9002    |
| MySQL       | `127.0.0.1:9003` (cliente) |
| phpMyAdmin  | http://127.0.0.1:9004    |

Credenciais MySQL: banco `fruit_ai`, usuário `fruit_ai`, senha `secret` (root: `root`).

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

## Migrations

```bash
docker compose exec fruit-ai-api php artisan migrate
docker compose exec fruit-ai-api php artisan storage:link
```

## Treinar o modelo de classificação

1. Adicione imagens em `fruit-ai-vision/datasets/fruit_ripeness/train`, `val` e `test` (18 pastas por split).
2. Valide o dataset:

```bash
docker compose exec fruit-ai-vision python -m app.training.validate_dataset
```

3. Treine o classificador:

```bash
docker compose exec fruit-ai-vision python -m app.training.train_classifier
```

4. O modelo final será salvo em:

```
fruit-ai-vision/models/fruit_ripeness_classifier.pt
```

### Quantidade recomendada de imagens

| Nível | Imagens por classe |
|-------|--------------------|
| Mínimo (faculdade) | 30 |
| Recomendado | 100 |
| Total de classes | 18 |

Sem o modelo treinado, a API Python usa `heuristic_fallback` (YOLO COCO + análise de cor).

## Frutas e estados suportados

**Frutas:** banana, apple, mango, tomato, strawberry, orange

**Estados:** unripe, ripe, rotten

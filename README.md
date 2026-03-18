# TF03 - Sistema de Blog Multi-Container

## Como rodar

docker-compose up -d --build

Acesse:
http://localhost

## API
GET /api/posts
POST /api/posts
PUT /api/posts/:id
DELETE /api/posts/:id

## Persistência
Volume blog-data mantém os dados
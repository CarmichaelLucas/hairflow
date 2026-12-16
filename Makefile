seed:
	@docker exec -it hairflow_api sh -c "cd src/; python -m hairflow.core.seeds"

up:
	@docker volume rm hairflow_postgres_data
	@docker-compose up hairflow_api

down:
	@docker-compose kill
	@docker-compose down

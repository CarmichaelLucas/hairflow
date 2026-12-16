seed:
	@docker exec -it hairflow_api sh -c "cd src/; python -m hairflow.core.seeds"

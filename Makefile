master/up:
	echo "Starting master container..."
	docker compose -f ServerMaster/compose.yml --env-file .env up -d

master/down:
	echo "Stopping master container..."
	docker compose -f ServerMaster/compose.yml --env-file .env down

master/build:
	echo "Building master container..."
	docker compose -f ServerMaster/compose.yml --env-file .env build

master/ps:
	echo "Listing master container processes..."
	docker compose -f ServerMaster/compose.yml --env-file .env ps

master/logs:
	echo "Listing master container processes..."
	docker compose -f ServerMaster/compose.yml --env-file .env logs -f

master/downV:
	echo "Stopping master container..."
	docker compose -f ServerMaster/compose.yml --env-file .env down -v

slave/up:
	echo "Starting slave container..."

develop/up:
	echo "Starting develop container..."

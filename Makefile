master/up:
	echo "Starting master container..."
	docker compose -f ServerMaster/compose.yml --env-file .env up --build

master/down:
	echo "Stopping master container..."
	docker compose -f ServerMaster/compose.yml --env-file .env down

master/build:
	echo "Building master container..."
	cd WebClient && npm run build

master/ps:
	echo "Listing master container processes..."
	docker compose -f ServerMaster/compose.yml --env-file .env ps

slave/up:
	echo "Starting slave container..."

develop/up:
	echo "Starting develop container..."

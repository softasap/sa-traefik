.PHONY: help up down restart logs update-certs reload-certs

help:
	@echo "Available targets:"
	@echo "  make up            - Start the traefik stack (docker compose up -d --wait)"
	@echo "  make down          - Stop the traefik stack"
	@echo "  make restart       - Restart the traefik container"
	@echo "  make logs          - Follow traefik logs"
	@echo "  make update-certs  - Download latest fiks.im wildcard certificates from GitHub"
	@echo "  make reload-certs  - update-certs + restart"

up:
	docker compose up -d --wait --remove-orphans

down:
	docker compose down

restart:
	docker compose restart traefik

logs:
	docker compose logs -f traefik

# Update fiks.im wildcard certificates from the latest GitHub release
# (https://github.com/Voronenko/fiks.im). The file provider watches the
# conf/ directory, but certificates are static config inputs — restart.
update-certs:
	@LATEST_TAG=$$(curl -s https://api.github.com/repos/Voronenko/fiks.im/releases/latest | grep '"tag_name"' | cut -d '"' -f 4) && \
	echo "Downloading certificates for version: $$LATEST_TAG" && \
	curl -sLo ./traefik_certs/fiksim_privkey.pem https://github.com/Voronenko/fiks.im/releases/download/$$LATEST_TAG/fiksim_privkey.pem && \
	curl -sLo ./traefik_certs/fiksim_cert.pem https://github.com/Voronenko/fiks.im/releases/download/$$LATEST_TAG/fiksim_cert.pem && \
	curl -sLo ./traefik_certs/fiksim_fullchain.pem https://github.com/Voronenko/fiks.im/releases/download/$$LATEST_TAG/fiksim_fullchain.pem && \
	chmod 600 ./traefik_certs/fiksim_*.pem && \
	echo "Certificates updated"

reload-certs: update-certs restart

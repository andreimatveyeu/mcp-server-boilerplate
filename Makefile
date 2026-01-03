.PHONY: build run

build:
	docker build --network=host \
	  $(if $(PIP_TRUSTED_HOST),--build-arg PIP_TRUSTED_HOST=$(PIP_TRUSTED_HOST)) \
	  $(if $(PIP_INDEX_URL),--build-arg PIP_INDEX_URL=$(PIP_INDEX_URL)) \
	  $(if $(PIP_NO_CACHE_DIR),--build-arg PIP_NO_CACHE_DIR=$(PIP_NO_CACHE_DIR)) \
	  -t mcp-server-boilerplate .

run:
	docker run \
	  --name mcp-server-boilerplate \
	  --rm \
	  -d \
	  -p 4900:4900 \
	  mcp-server-boilerplate

stop:
	docker stop mcp-server-boilerplate
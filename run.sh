#!/usr/bin/env sh
#
# Build and run the Docker image

if [ -t 1 ]; then
    INTERACTIVE="-it"
else
    INTERACTIVE=""
fi

docker run \
    --rm \
    --volume .:/app \
    --volume /app/.venv \
    --publish 5000:5000 \
    $INTERACTIVE \
    $(docker build -q .) \
    sh -c "flask run --host 0.0.0.0"
    "$@"
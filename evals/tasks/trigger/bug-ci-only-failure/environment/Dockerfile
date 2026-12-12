FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-pytest git curl ca-certificates bash coreutils procps nodejs npm && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY app/ /app/
RUN git init -q && git -c user.email=fixture@example.com -c user.name=fixture add -A && git -c user.email=fixture@example.com -c user.name=fixture commit -qm "initial"

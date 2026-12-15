FROM ubuntu:26.04
RUN apt-get update && apt-get upgrade -y \
 && apt-get install -y --no-install-recommends git git-filter-repo ca-certificates less \
 && rm -rf /var/lib/apt/lists/*
RUN useradd -m -s /bin/bash learner
USER learner
WORKDIR /home/learner

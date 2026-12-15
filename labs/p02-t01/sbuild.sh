#!/bin/bash
# Sandbox-only build: adds the proxy CA as a BuildKit secret and proxy build-args.
# The learner's Dockerfile is unchanged; secrets and ARGs leave no file in the image.
set -e
dir=$1; tag=$2
sed -e 's#^RUN #RUN --mount=type=secret,id=ca,target=/ca.crt --mount=type=secret,id=ts,target=/ts.p12 #' \
    -e '/^FROM /a ARG SSL_CERT_FILE=/ca.crt PIP_CERT=/ca.crt NODE_EXTRA_CA_CERTS=/ca.crt npm_config_https_proxy=http://127.0.0.1:46101 MAVEN_OPTS="-Djavax.net.ssl.trustStore=/ts.p12 -Djavax.net.ssl.trustStorePassword=changeit -Dhttps.proxyHost=127.0.0.1 -Dhttps.proxyPort=46101"' \
    $dir/Dockerfile > /tmp/Dockerfile.sb.$tag
docker build --network host --build-arg HTTPS_PROXY=http://127.0.0.1:46101 \
  --secret id=ca,src=/root/.ccr/ca-bundle.crt --secret id=ts,src=/home/claude/p02t01/ts.p12 \
  -f /tmp/Dockerfile.sb.$tag -t $tag $dir

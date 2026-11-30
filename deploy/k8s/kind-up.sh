#!/bin/sh
# One command from a clean clone to the full stack on a local kind cluster:
#   sh deploy/k8s/kind-up.sh
# Needs Docker, kind and kubectl. Re-running it rebuilds the images and rolls them out.
set -eu
cd "$(dirname "$0")/../.."
cluster=${KIND_CLUSTER:-orchestra-ai}
ns=orchestra-ai

[ -f .env ] || python3 scripts/setup_env.py
kind get clusters 2>/dev/null | grep -qx "$cluster" || kind create cluster --name "$cluster" --wait 120s
kubectl config use-context "kind-$cluster" >/dev/null

docker build -q -t orchestra-ai-backend:local backend >/dev/null
docker build -q -t orchestra-ai-web:local frontend >/dev/null
kind load docker-image --name "$cluster" orchestra-ai-backend:local orchestra-ai-web:local

kubectl apply -f deploy/k8s/namespace.yaml >/dev/null
# Secrets come from the private .env, the engine config from infra/: neither is copied into the manifests.
kubectl -n "$ns" create secret generic orchestra-ai-env --from-env-file=.env --dry-run=client -o yaml | kubectl apply -f - >/dev/null
kubectl -n "$ns" create configmap conductor-config --from-file=control-plane.properties=infra/conductor.properties \
  --dry-run=client -o yaml | kubectl apply -f - >/dev/null
kubectl apply -k deploy/k8s
kubectl -n "$ns" rollout restart deployment/api deployment/workers deployment/web >/dev/null

kubectl -n "$ns" rollout status statefulset/postgres --timeout=300s
for d in redis conductor api workers web; do kubectl -n "$ns" rollout status "deployment/$d" --timeout=600s; done
echo "Ready. Dashboard: kubectl -n $ns port-forward svc/web 3000  then open http://localhost:3000"

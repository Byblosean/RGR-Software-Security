docker compose up -d
if ($LASTEXITCODE -ne 0) { exit 1 }

docker run --rm --network container:target-nginx-1 --cap-add NET_ADMIN alpine:3.22 sh -c "if ip route show default | grep -q default; then ip route del default; fi"
if ($LASTEXITCODE -ne 0) { exit 1 }

docker compose ps -a
docker compose exec -T nginx cat /proc/net/route
# k3s-demo (poc ra5_2)

lo mínimo para demostrar: **clúster k3s** (2 masters + 2 workers) + **app flask/redis** + **grafana**.

## 1. clúster (4 vms linux)

**master 1**

```bash
curl -sfL https://get.k3s.io | sh -s - server --cluster-init
sudo cat /var/lib/rancher/k3s/server/node-token
```

**master 2** (sustituye ip y token)

```bash
curl -sfL https://get.k3s.io | K3S_TOKEN=<token> sh -s - server --server https://<ip-master-1>:6443
```

**workers** (en cada uno)

```bash
curl -sfL https://get.k3s.io | K3S_URL=https://<ip-master-1>:6443 K3S_TOKEN=<token> sh -
```

**tu pc**

```bash
scp root@<ip-master-1>:/etc/rancher/k3s/k3s.yaml ~/.kube/config
# en el fichero, cambia 127.0.0.1 por la ip del master-1
kubectl get nodes   # deben salir 4 nodos ready
```

---

## 2. app de ejemplo

**docker** (prueba rápida en un solo pc)

```bash
cd demo-app
docker compose up -d --build
curl http://localhost:8080
```

**kubernetes** (cuando el clúster esté listo)

```bash
cd demo-app
docker build -t friendlyhello:local .
# sin registry: en cada nodo → docker save friendlyhello:local | sudo k3s ctr images import -

kubectl apply -f k8s/app.yaml
kubectl get pods -n demo
curl http://<ip-de-un-worker>:30080
```

---

## 3. grafana

necesitas `helm` instalado y `kubectl` apuntando al clúster.

```bash
./grafana.sh
```

abre en el navegador: `http://<ip-de-un-nodo>:30300`  
usuario: `admin`  
contraseña:

```bash
kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 -d; echo
```

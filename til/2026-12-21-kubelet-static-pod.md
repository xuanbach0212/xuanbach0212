# Why kubelet has no static Pod manifest

The kubelet is the agent that starts static Pods, so it cannot be one itself. It runs on each node as a system service.

On a kubeadm cluster, the manifests in `/etc/kubernetes/manifests/` are for control plane components such as `kube-apiserver` and `etcd`.

To check the kubelet:

```bash
systemctl status kubelet
journalctl -u kubelet
cat /var/lib/kubelet/config.yaml
```

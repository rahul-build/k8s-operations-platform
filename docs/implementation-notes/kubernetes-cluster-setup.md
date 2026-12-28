\# Kubernetes Cluster Setup and Infrastructure Validation



\## 1. Objective



I created a dedicated and reproducible Kubernetes environment for the Kubernetes Operations Platform.



The objective was to establish an isolated local cluster where I could deploy, inspect, monitor and troubleshoot Kubernetes workloads without depending on resources from previous projects.



I used kind (Kubernetes in Docker) to create the local Kubernetes cluster.



\## 2. Architecture



The cluster contains two Kubernetes nodes:



| Component | Configuration |

|---|---|

| Cluster name | k8s-ops-platform |

| Cluster tool | kind |

| Control-plane nodes | 1 |

| Worker nodes | 1 |

| Kubernetes version | v1.36.4 |

| Container runtime | containerd |

| CNI | kindnet |

| DNS | CoreDNS |

| Service networking | kube-proxy |

| Storage provisioner | local-path-provisioner |



I selected a two-node configuration to keep local resource consumption manageable while maintaining separate control-plane and worker responsibilities.



The cluster uses kind's default networking configuration.



\## 3. Environment and Version Pinning



I verified the following environment before creating the cluster:



| Component | Version or configuration |

|---|---|

| Operating system | Windows AMD64 |

| Docker Client | 29.10.2 |

| Docker Server | 29.10.2 |

| kind | v0.33.0 |

| kubectl | v1.36.1 |

| Kubernetes node image | v1.36.4 |

| Cgroup driver | cgroupfs |

| Cgroup version | 2 |



I pinned the Kubernetes node image using its SHA-256 digest instead of relying only on a mutable image tag.



This makes the cluster configuration more reproducible.



\## 4. Cluster Configuration



Configuration file:



`kubernetes/kind/cluster.yaml`



The configuration defines:



\- One control-plane node.

\- One worker node.

\- The same Kubernetes node image for both nodes.

\- An explicitly pinned image digest.



I kept the cluster configuration in Git so that the environment can be recreated from the repository.



\## 5. Dedicated Kubeconfig



I exported the cluster configuration to a separate kubeconfig file:



`\~/.kube/k8s-ops-platform.config`



I used this file explicitly with kubectl commands.



Example:



```powershell

kubectl --kubeconfig "$HOME/.kube/k8s-ops-platform.config" get nodes

```



This avoids depending on the default kubeconfig and reduces the risk of accidentally operating against another Kubernetes cluster.



The host API endpoint uses a dynamically assigned localhost port. I therefore use the kubeconfig rather than hardcoding the port in scripts.

## 6. Troubleshooting: Kubelet Startup Failure

### Problem

During the initial cluster creation, kind repeatedly failed while waiting for the Kubernetes control-plane to become ready.

The API server connection attempts returned:

`connect: connection refused`

Initially, I investigated whether Docker resource limitations or Kubernetes startup problems were responsible.

### Investigation

I retained the failed kind node containers and inspected the kubelet logs.

The logs showed:

`kubelet is configured to not run on a host using cgroup v1`

I then checked the Docker daemon configuration:

```powershell
docker info --format "Cgroup Driver: {{.CgroupDriver}} | Cgroup Version: {{.CgroupVersion}}"
# RetailMart responsibility map – practice tasks

Only describe a task as professional work experience if you actually performed it.

| Area | Project practice / responsibilities |
|---|---|
| Git/GitHub | Feature branches, commits, merges, tags, releases and repository management. |
| Jenkins | Pipeline checkout, test, Docker build, ECR push, EKS deploy, webhook setup, failed-build investigation and rollback. |
| Docker | Review/create Dockerfile, build/tag images, inspect containers and logs. |
| Kubernetes/EKS | Deployments, Pods, Services, ConfigMaps, Secrets, Ingress, StatefulSets/PersistentVolumes as an extension, scaling, health checks and rollback. |
| Terraform | Provision VPC, public/private subnets, EKS, EC2/node groups, IAM roles, ECR; review plan/apply/destroy. |
| EC2/Linux | SSH/SSM access, service checks, disk/CPU/memory checks, logs, shell commands and connectivity troubleshooting. |
| VPC/networking | Route tables, Internet/NAT gateways, security groups, private/public subnet design and EKS networking. |
| IAM/security | Least-privilege Jenkins role, workload permissions, credentials/secrets handling and access troubleshooting. |
| CloudWatch | Application/cluster logs, alarms, metrics and investigation of alerts. |
| CloudTrail | Audit AWS API activity and investigate resource changes. |
| AWS Config/Security Hub | Review compliance findings; remediate public S3 access, broad security groups/IAM permissions and missing encryption. |
| S3/KMS | Store static assets/backups; block public access and enable encryption. |
| ALB/Route 53 | Expose the application through AWS Load Balancer Controller; configure DNS only for a domain you own. |
| RDS | Optional extension: move product/order data into a private managed database, configure subnet groups, security groups, backups and monitoring. |
| EBS/EFS | EBS-backed worker storage; optional EFS shared persistent storage using Kubernetes PV/PVC. |
| Auto Scaling | EKS node-group scaling and Kubernetes replica scaling. |
| Lambda | Optional event-driven or scheduled housekeeping task. |
| Troubleshooting | Investigate failed pipelines, image pull errors, unhealthy pods, failed ALB health checks, access issues and performance alerts. |
| Operations/support | Record tickets/incidents, test fixes, document procedures, validate application health and coordinate with developers. |

## Realistic scenarios to practise
1. Jenkins test stage fails: inspect console output, reproduce the test, fix and rerun.
2. ECR push denied: check the Jenkins EC2 IAM role and repository-scoped permissions.
3. Pod has ImagePullBackOff: verify ECR URI/tag and node pull permissions.
4. Pod restarts: inspect `kubectl describe pod`, logs, probes and resource limits.
5. ALB target unhealthy: check Service port, pod readiness, security groups and `/health`.
6. Release introduces a problem: inspect rollout history and use `kubectl rollout undo`.
7. Security Hub reports public S3 access: block public access and remove an unnecessary public policy.
8. SSH is open to `0.0.0.0/0`: restrict source IP or use Systems Manager Session Manager.
9. IAM permissions are too broad: narrow actions and resources.
10. CloudWatch alarm triggers: inspect metrics/logs, resolve impact, validate and document.

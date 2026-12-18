# RetailMart – E-commerce DevOps Practice Project

This is a realistic **practice project**: a small storefront deployed through a DevOps workflow. It is not a claim of millions of customers or dozens of microservices.

## Features
- Product catalogue, session-based cart, simulated checkout, `/health` endpoint.
- Python Flask application; Docker container; Jenkins pipeline; GitHub source control.
- Terraform starter for VPC, EKS and ECR; Kubernetes manifests.
- Operational exercises for EC2/Linux, IAM, CloudWatch, CloudTrail, Security Hub and AWS Config.

## Architecture
GitHub → Jenkins on EC2 → tests → Docker image → Amazon ECR → Amazon EKS → Kubernetes Service/Ingress → customers.
Terraform provisions VPC/subnets, EKS/node group and ECR. CloudWatch is used for logs/alarms.

## Important
- Checkout is simulated. Do not enter real customer or payment data.
- EKS, EC2, NAT Gateway, load balancers, RDS and EFS can incur charges. Review costs and destroy lab resources after use.
- Never commit AWS credentials, PEM files, passwords, GitHub tokens or Terraform state.
- Use an EC2 IAM role for Jenkins; do not hardcode AWS keys.
- The Ingress template requires AWS Load Balancer Controller setup before it can create a working ALB.
- Optional services (RDS, S3, EFS, KMS, Route 53, Lambda) are practice extensions, not all created by the base Terraform.

## Structure
`app/` Flask store · `tests/` tests · `Dockerfile` · `Jenkinsfile` · `k8s/` manifests · `terraform/` infrastructure · `docs/` runbooks.

## Run locally (Windows)
Install Python 3.11+:
```powershell
cd app
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. To run tests from repository root:
```powershell
pip install -r app/requirements.txt
pip install pytest
$env:PYTHONPATH="."
pytest -q
```

## Push to GitHub
Create an empty GitHub repository, then run from this project directory:
```bash
git init
git add .
git commit -m "Initial RetailMart application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/jenkins-devops-project.git
git push -u origin main
```
For HTTPS, use a GitHub token (not your account password) or configure SSH. Never share tokens in chat.

## Terraform
From `terraform/`, on a machine with Terraform and AWS CLI configured:
```bash
terraform init
terraform fmt -recursive
terraform validate
terraform plan
```
Review the plan and costs before `terraform apply`. Replace `REPLACE_WITH_YOUR_PUBLIC_IP/32` in `main.tf` with your trusted public IP CIDR before applying. The example creates an EKS cluster, worker node group, VPC with NAT, and ECR; this can be costly.

After apply:
```bash
aws eks update-kubeconfig --region eu-north-1 --name retailmart-eks
kubectl get nodes
```

## Jenkins prerequisites
Jenkins agent needs Git, Python 3, Docker, AWS CLI v2 and kubectl. The Jenkins EC2 instance needs a least-privilege IAM role to push to the specific ECR repository and access the EKS cluster. Configure these Jenkins environment values:
- `AWS_DEFAULT_REGION`
- `ECR_REPOSITORY` (full ECR repository URI)
- `EKS_CLUSTER_NAME`
- `AWS_ACCOUNT_ID` (used for ECR login if you adapt the pipeline)

Create a Pipeline job pointing to this repository, Script Path `Jenkinsfile`. First run a manual build; add a GitHub webhook only after manual checkout/build works.

## Deploy / validate
The pipeline updates the Kubernetes Deployment image and waits for rollout. Apply namespace/configmap/deployment/service manifests once:
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```
For a simple test without Ingress:
```bash
kubectl port-forward service/retailmart-service 8080:80 -n retailmart
```
Then open http://127.0.0.1:8080 on the machine running port-forward.

## Troubleshooting
```bash
kubectl get pods,deployments,services -n retailmart
kubectl describe pod POD_NAME -n retailmart
kubectl logs deployment/retailmart -n retailmart
kubectl rollout history deployment/retailmart -n retailmart
kubectl rollout undo deployment/retailmart -n retailmart
```

## Cleanup
Run `terraform destroy` from `terraform/` for resources managed there. Also check and remove separately created load balancers, volumes, snapshots, log groups and other lab resources. Verify billing afterwards.
